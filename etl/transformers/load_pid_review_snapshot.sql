-- Docs: https://docs.mage.ai/guides/sql-blocks
select snapshot_day, platform, PID, SPU,
    avg(pid_reviews.average_star) avg_star,
    sum(review_quantity) review_quantity,
    sum(adjusted_quantity) rating_quantity,
    sum(pid_reviews.total_star) total_star,
    total_star / rating_quantity average_star
from (
    select * from (
        select 
            snapshot_day ,
            platform,
            record_date ,
            if(isNull(variation_asin) or variation_asin ='', asin, variation_asin) parent_asin,
            if(isNull(variation_asin), 'child', 'parent') asin_type,
            PID,
            SPU,
            toFloat64(average_star) average_star ,
            ifnull(toFloat64(average_star), 0.0) average_star_adj ,
            ifnull(toInt64(review_quantity), 0) review_quantity ,
            ifnull(toInt64(rating_quantity), 0) rating_quantity ,
            if((not isNull(scrs.average_star) and toFloat64(scrs.average_star)>0) and rating_quantity=0, 1, rating_quantity) adjusted_quantity,
            ifnull(average_star_adj * adjusted_quantity, 0.0) total_star, 
            ROW_NUMBER () over (PARTITION by snapshot_day, platform, SPU, PID, parent_asin order by rating_quantity desc, review_quantity desc) rn 
        from {{ df_1 }} scrs where asin!='' and PID != '' -- and SPU != '' and SPU != '-'
        -- where parent_asin='B09NM61BV4'
        -- and PID = 'P100296040'
        --and asin in ('B0DXBRMHCL', 'B0DYP24V9B', 'B0DYP2C6B5')
    ) where rn = 1
) pid_reviews
group by snapshot_day, platform, PID, SPU
