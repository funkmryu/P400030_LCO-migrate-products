query = """
select
m0.mcnt as "CD",
m1.mcnt as "DVD",
m2.mcnt as "DL",
m3.mcnt as "ST",
m4.mcnt as "Resume",
m5.mcnt as "Binder",
m6.mcnt as "Apdx",
m7.mcnt as "Ticket",
m8.mcnt as "VST",
m9.mcnt as "SST",
m10.mcnt as "MBResume",
m11.mcnt as "Tool"
from units u
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 0  order by ui.unit_id ) m0 on u.id = m0.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 1  order by ui.unit_id ) m1 on u.id = m1.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 2  order by ui.unit_id ) m2 on u.id = m2.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 3  order by ui.unit_id ) m3 on u.id = m3.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 4  order by ui.unit_id ) m4 on u.id = m4.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 5  order by ui.unit_id ) m5 on u.id = m5.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 6  order by ui.unit_id ) m6 on u.id = m6.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 7  order by ui.unit_id ) m7 on u.id = m7.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 8  order by ui.unit_id ) m8 on u.id = m8.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 9  order by ui.unit_id ) m9 on u.id = m9.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 10  order by ui.unit_id ) m10 on u.id = m10.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 11  order by ui.unit_id ) m11 on u.id = m11.uid
group by m0.medium,m0.mcnt,m1.medium,m1.mcnt,m2.medium,m2.mcnt,m3.medium,m3.mcnt,m4.medium,m4.mcnt,m5.medium,m5.mcnt,m6.medium,m6.mcnt,m7.medium,m7.mcnt,m8.medium,m8.mcnt,m9.medium,m9.mcnt,m10.medium,m10.mcnt,m11.medium,m11.mcnt
order by count(u.id) desc
"""

query_dl_patterns = """
select
m0.mcnt as "CD",
m1.mcnt as "DVD",
m2.mcnt as "DL",
m3.mcnt as "ST",
m4.mcnt as "Resume",
m5.mcnt as "Binder",
m6.mcnt as "Apdx",
m7.mcnt as "Ticket",
m8.mcnt as "VST",
m9.mcnt as "SST",
m10.mcnt as "MBResume",
m11.mcnt as "Tool"
from units u
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 0  order by ui.unit_id ) m0 on u.id = m0.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 1  order by ui.unit_id ) m1 on u.id = m1.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 2  order by ui.unit_id ) m2 on u.id = m2.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 3  order by ui.unit_id ) m3 on u.id = m3.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 4  order by ui.unit_id ) m4 on u.id = m4.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 5  order by ui.unit_id ) m5 on u.id = m5.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 6  order by ui.unit_id ) m6 on u.id = m6.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 7  order by ui.unit_id ) m7 on u.id = m7.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 8  order by ui.unit_id ) m8 on u.id = m8.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 9  order by ui.unit_id ) m9 on u.id = m9.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 10  order by ui.unit_id ) m10 on u.id = m10.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 11  order by ui.unit_id ) m11 on u.id = m11.uid
where (m0.mcnt is null and m1.mcnt is null and m3 is null and m8.mcnt is null)
and (m2.mcnt >= 1)
group by m0.medium,m0.mcnt,m1.medium,m1.mcnt,m2.medium,m2.mcnt,m3.medium,m3.mcnt,m4.medium,m4.mcnt,m5.medium,m5.mcnt,m6.medium,m6.mcnt,m7.medium,m7.mcnt,m8.medium,m8.mcnt,m9.medium,m9.mcnt,m10.medium,m10.mcnt,m11.medium,m11.mcnt
order by count(u.id) desc
"""

query_st_patterns = """
select
m0.mcnt as "CD",
m1.mcnt as "DVD",
m2.mcnt as "DL",
m3.mcnt as "ST",
m4.mcnt as "Resume",
m5.mcnt as "Binder",
m6.mcnt as "Apdx",
m7.mcnt as "Ticket",
m8.mcnt as "VST",
m9.mcnt as "SST",
m10.mcnt as "MBResume",
m11.mcnt as "Tool"
from units u
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 0  order by ui.unit_id ) m0 on u.id = m0.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 1  order by ui.unit_id ) m1 on u.id = m1.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 2  order by ui.unit_id ) m2 on u.id = m2.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 3  order by ui.unit_id ) m3 on u.id = m3.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 4  order by ui.unit_id ) m4 on u.id = m4.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 5  order by ui.unit_id ) m5 on u.id = m5.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 6  order by ui.unit_id ) m6 on u.id = m6.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 7  order by ui.unit_id ) m7 on u.id = m7.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 8  order by ui.unit_id ) m8 on u.id = m8.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 9  order by ui.unit_id ) m9 on u.id = m9.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 10  order by ui.unit_id ) m10 on u.id = m10.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 11  order by ui.unit_id ) m11 on u.id = m11.uid
where (m0.mcnt is null and m1.mcnt is null and m2 is null and m8.mcnt is null)
and (m3.mcnt >= 1)
group by m0.medium,m0.mcnt,m1.medium,m1.mcnt,m2.medium,m2.mcnt,m3.medium,m3.mcnt,m4.medium,m4.mcnt,m5.medium,m5.mcnt,m6.medium,m6.mcnt,m7.medium,m7.mcnt,m8.medium,m8.mcnt,m9.medium,m9.mcnt,m10.medium,m10.mcnt,m11.medium,m11.mcnt
order by count(u.id) desc
"""

query_vst_patterns = """
select
m0.mcnt as "CD",
m1.mcnt as "DVD",
m2.mcnt as "DL",
m3.mcnt as "ST",
m4.mcnt as "Resume",
m5.mcnt as "Binder",
m6.mcnt as "Apdx",
m7.mcnt as "Ticket",
m8.mcnt as "VST",
m9.mcnt as "SST",
m10.mcnt as "MBResume",
m11.mcnt as "Tool"
from units u
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 0  order by ui.unit_id ) m0 on u.id = m0.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 1  order by ui.unit_id ) m1 on u.id = m1.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 2  order by ui.unit_id ) m2 on u.id = m2.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 3  order by ui.unit_id ) m3 on u.id = m3.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 4  order by ui.unit_id ) m4 on u.id = m4.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 5  order by ui.unit_id ) m5 on u.id = m5.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 6  order by ui.unit_id ) m6 on u.id = m6.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 7  order by ui.unit_id ) m7 on u.id = m7.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 8  order by ui.unit_id ) m8 on u.id = m8.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 9  order by ui.unit_id ) m9 on u.id = m9.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 10  order by ui.unit_id ) m10 on u.id = m10.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 11  order by ui.unit_id ) m11 on u.id = m11.uid
where (m0.mcnt is null and m1.mcnt is null and m2 is null and m3.mcnt is null)
and (m8.mcnt >= 1)
group by m0.medium,m0.mcnt,m1.medium,m1.mcnt,m2.medium,m2.mcnt,m3.medium,m3.mcnt,m4.medium,m4.mcnt,m5.medium,m5.mcnt,m6.medium,m6.mcnt,m7.medium,m7.mcnt,m8.medium,m8.mcnt,m9.medium,m9.mcnt,m10.medium,m10.mcnt,m11.medium,m11.mcnt
order by count(u.id) desc
"""

query_other_patterns = """
select
m0.mcnt as "CD",
m1.mcnt as "DVD",
m2.mcnt as "DL",
m3.mcnt as "ST",
m4.mcnt as "Resume",
m5.mcnt as "Binder",
m6.mcnt as "Apdx",
m7.mcnt as "Ticket",
m8.mcnt as "VST",
m9.mcnt as "SST",
m10.mcnt as "MBResume",
m11.mcnt as "Tool"
from units u
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 0  order by ui.unit_id ) m0 on u.id = m0.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 1  order by ui.unit_id ) m1 on u.id = m1.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 2  order by ui.unit_id ) m2 on u.id = m2.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 3  order by ui.unit_id ) m3 on u.id = m3.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 4  order by ui.unit_id ) m4 on u.id = m4.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 5  order by ui.unit_id ) m5 on u.id = m5.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 6  order by ui.unit_id ) m6 on u.id = m6.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 7  order by ui.unit_id ) m7 on u.id = m7.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 8  order by ui.unit_id ) m8 on u.id = m8.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 9  order by ui.unit_id ) m9 on u.id = m9.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 10  order by ui.unit_id ) m10 on u.id = m10.uid
left join (select ui.unit_id as uid, i.medium, count(ui.unit_id) as mcnt from unit_items ui inner join items i on i.id = ui.item_id group by ui.unit_id,i.medium having i.medium = 11  order by ui.unit_id ) m11 on u.id = m11.uid
where (m0.mcnt is null and m1.mcnt is null and m2.mcnt is null and m3.mcnt >= 1 and m4.mcnt >= 1 and m5.mcnt is null and m6.mcnt is null and m7.mcnt is null and m8.mcnt >= 1 and m9.mcnt is null and m10.mcnt is null and m11.mcnt is null)
group by m0.medium,m0.mcnt,m1.medium,m1.mcnt,m2.medium,m2.mcnt,m3.medium,m3.mcnt,m4.medium,m4.mcnt,m5.medium,m5.mcnt,m6.medium,m6.mcnt,m7.medium,m7.mcnt,m8.medium,m8.mcnt,m9.medium,m9.mcnt,m10.medium,m10.mcnt,m11.medium,m11.mcnt
order by count(u.id) desc
"""
