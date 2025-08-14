
insert into table rs_dw.erp_shop_info
SELECT * FROM remote('192.168.31.61:19000', 'rs_dw','erp_shop_info','bi_admin','bi@rsjc1@34' ) ;

optimize table rs_dw.erp_shop_info;