#Python Operators
print(10 + 5)

jumlah1 = 100 + 50      # 150 (100 + 50)
jumlah2 = jumlah1 + 250    # 400 (150 + 250)
jumlah3 = jumlah2 + jumlah2   # 800 (400 + 400)

#Python Arithmetic Operators
"""
+	Addition	x + y	
-	Subtraction	x - y	
*	Multiplication	x * y	
/	Division	x / y	
%	Modulus	x % y	
**	Exponentiation	x ** y
//	Floor division	x // y
"""
x = 15
y = 4
print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(x % y)
print(x ** y)
print(x // y)

#Assignment Operators
"""
=	x = 5	x = 5	
+=	x += 3	x = x + 3	
-=	x -= 3	x = x - 3	
*=	x *= 3	x = x * 3	
/=	x /= 3	x = x / 3	
%=	x %= 3	x = x % 3	
//=	x //= 3	x = x // 3	
**=	x **= 3	x = x ** 3	
&=	x &= 3	x = x & 3	
|=	x |= 3	x = x | 3	
^=	x ^= 3	x = x ^ 3	
>>=	x >>= 3	x = x >> 3	
<<=	x <<= 3	x = x << 3	
:=	print(x := 3)	x = 3
print(x)
"""

#Comparison Operators
"""
==	Equal	x == y	
!=	tidak sama	x != y	
>	lebih besar	x > y	
<	lebih kecil	x < y	
>=	lebih besar sama dengan	x >= y	
<=	lebih kecil sama dengan	x <= y
"""

#Logical Operators
"""
and True jika keduanya benar, contoh: x < 5 and  x < 10
or  True jika keduanya atau salah satunya benar, contoh: x < 5 or x < 4
not membalikan nilai True menjadi False atau sebaliknya, contoh: not(x < 5 and x < 10)
"""

#Identity Operators
"""
is      True jika sama          x is y
is not  True jika tidak sama    x is not y
"""

#Python Membership Operators
"""
in       True jika spesifik nilai ada didalam objek           x in y true
not in   True jika spesifik nilai tidak ada didalam objek     x not in y true
"""

#Python Bitwise Operators
"""
& 	AND	Sets each bit to 1 if both bits are 1	x & y	
|	OR	Sets each bit to 1 if one of two bits is 1	x | y	
^	XOR	Sets each bit to 1 if only one of two bits is 1	x ^ y	
~	NOT	Inverts all the bits	~x	
<<	Zero fill left shift	Shift left by pushing zeros in from the right and let the leftmost bits fall off	x << 2	
>>	Signed right shift	Shift right by pushing copies of the leftmost bit in from the left, and let the rightmost bits fall off	x >> 2	
"""

#Python Operator Precedence
"""
()
**
+x -x ~x
* / // %
+ -
<< >>
&
^
|
==  !=  >  >=  <  <=  is  is not  in  not in
not
and
or
"""