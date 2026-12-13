for the first notebook (manual implementation):

the original network (4x3x3) had no problem reaching an error below 0.1 by epoch 500, pretty consistently too.

the extended network (4x3x3x3x3) proved VERY inconsistent, looking at the graph, there's 4 distinguishable regions: a sudden drop at the very start, a plateau around ~0.67, then another sharp drop to around the mid 0.3's, and finally a small bump at the end, that goes up slightly then drops to slightly above 0.2. however, it was common for different iterations to not "reach" the latter regions of the graph, most didn't show the bump at the end, and more than a few didn't even get past the 'plateau', finishing epoch 500 with a terrible error around 0.67 or higher.

comparing the two, the smaller network beats the extended one every time, even the best iterations of the 4 layers didn't get close to reaching under 0.2, while the original '2 layer' could do so without trouble, and much more consistently.


notebook 2 (keras):

frankly, the results were notably more boring than the other implementation, which i guess is a good thing.

the original network (4x3x3) behaves almost linearly, like a bent wire, the error starts usually around 0.26, drops pretty quickly to around 0.22 by epoch 100, then slows down until reaching close to 0.16 or below by epoch 500.

the extended network (4x3x3x3x3) behaves like a more exagerated version, the early drop is much sharper, and then it behaves almost asymptotically, never quite reaching under 0.222, even across iterations, except in the rare occasion that it got lucky with the starting weights.

however, same as the manual implementation, the smaller network beat the extended network **every time**. and it isn't even close.


i believe the reason why the smaller network beats the bigger one across both implementations could be that there are less weights that need to adjust, less 'pegs to tune' so to speak. i think having more variables that need adjusting could introduce more 'noise' that needs to settle down over time. thus, having such a small number of epochs could end up benefitting the smaller network, while the bigger one might have more 'potential' but need a bigger training window.
