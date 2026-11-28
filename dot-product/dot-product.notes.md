i tried to solve it using np.dot(x, y) -&gt; 0.08 ms
using math.sumprod -&gt; 0.01ms

why?
sumprod is faster because it doesnt copy the lists first

here is how [np.dot](http://np.dot) works

-&gt; convert the 2 lists to arrays

-&gt; the multiply and add 

-&gt; the rest: argument checks and type detection

[np.dot](http://np.dot) in maths is faster where it gets the dot production much faster than sumprod but with list inputs [np.dot](http://np.dot) spends almost all its time preparing the data.