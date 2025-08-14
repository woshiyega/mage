-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
	toDateTime(substring('{{ interval_start_datetime }}', 1, 19)) snapshot_day,
	'AMAZON' platform,
	toDate(toString(record_date)) record_date,
	MSKU,
	PID,
	SPU,
	group_msku,
	market_id,
	shop_name,
	asin,
	variation_asin,
	group_asin,
	brand_name,
	ess_id,
	title,
	state,
	spu,
	add_date,
	toString(average_star) average_star,
	toString(review_quantity) review_quantity,
	toString(rating_quantity) rating_quantity
from (
    select
		esars.record_date record_date,
		ess.seller_sku MSKU,
		epm.products_id PID,
		epm.spu SPU,
		ess.group_msku group_msku,
		ifnull(concat(em.alias, ':', upper(substr(em.name, length(em.name)-1,2))), '') shop_name,
		ess.market_id market_id,
		ess.asin asin,
		ess.variation_asin variation_asin,
		ess.group_asin group_asin,
		ess.brand_name brand_name,
		ess.id ess_id,
		case when ess.state=0 then '在售' when ess.state=1 then '无用' when ess.state=2 then '停售' when ess.state=3 then '不完整' when ess.state=4 then '删除' end state,
		ess.crawl_title title,
		ess.spu spu,
		ess.add_date add_date,
		esars.average_star average_star ,
		esars.review_quantity review_quantity,
		esars.rating_quantity rating_quantity,
		ROW_NUMBER() over(PARTITION by asin, MSKU, market_id order by record_date desc) rn
	from e_rsjc.e_sale_selling ess 
	left join rs_dw.dim_msku_pid_spu epm
		on ess.seller_sku = epm.msku
	left join
	(
	    select 
			if(a.average_star>0 and a.rating_quantity>0, a.average_star, NULL) average_star,
			if(a.review_quantity>0, a.review_quantity, NULL) review_quantity,
			if(a.rating_quantity>0, a.rating_quantity, NULL) rating_quantity, 
			market_id,
			asin, record_date
		from (
	    	select 
				average_star, review_quantity, rating_quantity, market_id, asin, record_date, 
	    		ROW_NUMBER() over(PARTITION by asin, market_id order by record_date desc) rn 
			from e_rsjc.e_sale_average_review_star
		    where record_date<= toDate(substring('{{ interval_start_datetime }}', 1, 10))
		) a where rn=1
	) esars 
		on esars.asin = ess.asin and esars.market_id = ess.market_id 
	left join e_rsjc.e_market em 
		on ess.market_id = em.id
	-- where esars.asin ='B0BW93J43R'
 	-- where asin = 'B0BKT3MWDK'
	-- order by record_date desc
) reviews
--where asin in ('B0DXBRMHCL', 'B0DYP24V9B', 'B0DYP2C6B5')
