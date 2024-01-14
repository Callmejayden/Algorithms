3.10

Show that if d(n) is O(f(n)) and e(n) is O(g(n)),
then the product d(n)e(n) is O(f(n)g(n))

d(n)e(n) = d(n) * e(n)

d(n) is O(f(n)) & e(n) is O(g(n)) so:

d(n) <= c * f(n)
e(n) <= c * g(n)

substitute:

d(n) * e(n) <= C1 * f(n) * C2 * g(n)
d(n)e(n) <= C * f(n)g(n)