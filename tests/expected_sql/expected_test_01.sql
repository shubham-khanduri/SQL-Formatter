select u.name,
       u.email,
       p.title,
       case
         when p.d = "r" then
           "d"
         else
           "asdfa"
       end ca
  from users u
 inner join profiles p
    on u.id = p.user_id
   and u.t = p.t
 where u.age > 21
   and u.st = "ON"
    or p.y = "Y";
