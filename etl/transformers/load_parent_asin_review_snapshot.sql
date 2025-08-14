-- Docs: https://docs.mage.ai/guides/sql-blocks
select snapshot_day, platform, record_date, parent_asin, asin_type, average_star, review_quantity, rating_quantity from (
	select 
		snapshot_day ,
		platform,
		record_date ,
		if(isNull(variation_asin) or variation_asin ='', asin, variation_asin) parent_asin,
		if(isNull(variation_asin), 'child', 'parent') asin_type,
		average_star ,
		review_quantity ,
		rating_quantity ,
		ROW_NUMBER () over (PARTITION by snapshot_day,platform ,parent_asin order by rating_quantity desc, review_quantity desc) rn 
	from {{ df_1 }} scrs where asin!=''
	-- where parent_asin='B09NM61BV4'
) rating where rn = 1