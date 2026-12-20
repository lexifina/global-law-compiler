with unique_links as (
 select k,key,count(*) n,bool_or(ambiguous) amb from links group by k,key
), totals as (
 select k,sum(n) n,count(key) t,countif(amb and key is not null) m
 from unique_links group by k
), graded as (
 select k,countif(status='copy') c,countif(status='official') o,countif(status='rejected') r
 from unique_links join (select key,status from existing where scope='law' and status in ('copy','official','rejected')) using(key)
 group by k
)
select k,n::bigint,t,coalesce(c,0),coalesce(o,0),coalesce(r,0),m from totals left join graded using(k)
