# 4-Minute Presentation Script

Target length: about 4 minutes.  
Practice target: 3:45 to 3:55, leaving a small buffer.

## Slide 1 - Title, Hook, and Research Question

Time: 30-35 seconds  
Goal: Explain the topic and the main question.

下午好各位，让我们从最基本的想法开始，我的论文是关于sp500指数增强策略

Good afternoon, everyone. Let me start with the basic idea. My thesis is about S&P 500 index enhancement. 

我不在试图替换指数，我从指数权重开始，然后在这之上做小主动偏移

I am not trying to replace the index. Instead, I start from the S&P 500 weights, and then make small active tilts o n them.

所以我的主要研究问题是： 因子信号，状态信号，残差alpha信号是否可以在整体组合与基准相近的情况下提升组合表现

So the research question is: can factor signals, regime information, and residual-alpha signals improve performance, while the portfolio still stays close to the benchmark? 

## Slide 2 - Framework: Spend Active Risk Around the Benchmark

Time: 40-45 seconds  
Goal: Explain the full portfolio framework.

This slide shows the portfolio design. The benchmark is always the anchor, and the strategy can only spend a limited active budget around it.

So, first, I create factor directions from four characteristics: earnings yield, gross profitability, investment, and momentum. Then, I let the factor weights change over time, but I shrink them back toward a stable static mix. After that, I use the bear-market probability to adjust the mix. And finally, I add a stock-level residual-alpha tilt.

All of these steps are translated back into one long-only portfolio. So the final portfolio is still close to the benchmark. Now let me show the model map.

## Slide 3 - Method: One-Month-Ahead Out-of-Sample Pipeline

Time: 45-50 seconds  
Goal: Explain the model map in plain language.

Here, timing is the main point. At month t, I only use the information set F t. Then I form the portfolio weights, and I evaluate the realized return at t plus one.

Now, let me walk through the model map from top to bottom. At the top, I split each stock's next-month return into two parts. The first part is the factor component, from factor exposures and next-month factor payoffs. The second part is the residual component, which is not explained by the factors.

Then, on the left side, I forecast each factor payoff and estimate the probability that next month is a bear state. These two signals give the weights on earnings yield, profitability, investment, and momentum.

On the right side, I forecast residual alpha for each stock. Finally, I combine the factor long-short portfolios and residual-alpha signal into active positions, add them to benchmark weights, and normalize the result into a long-only portfolio. Here, N plus simply means I clip negative weights and rescale the remaining weights to sum to one. So now the question is: does it work?

## Slide 4 - Results: Does It Improve the Benchmark?

Time: 60-65 seconds  
Goal: State the main empirical result clearly.

So what do we find? In this sample, the answer is yes. At the full budget, the benchmark earns 9.25 percent per year, while the full strategy earns 12.78 percent. Tracking error is 3.40 percent, and the information ratio is 0.927.

The drawdown also improves. The benchmark maximum drawdown is minus 50.30 percent, while the full strategy is minus 42.58 percent.

The chart shows cumulative active wealth over the benchmark. The key point is that most of the improvement comes from static factor allocation. Timing, regime, and residual alpha add smaller improvements. So the complex layers refine the base strategy; they do not drive the whole result. That brings me to the final takeaway.

## Slide 5 - Takeaway, Limits, and Closing

Time: 50-55 seconds  
Goal: Answer the research question and close.

To close, the main takeaway is that index enhancement works here only with discipline. The portfolio stays long-only, stays close to the S&P 500, and uses active budgets to limit how far it can move away from the benchmark.

The chart on the right reinforces this point. Across active budgets, most of the lift comes from the static factor allocation. Timing, regime adjustment, and residual alpha are smaller refinements. So the result is not driven by one complicated model; it is mainly disciplined factor exposure around the benchmark.

Of course, the study has limits: monthly data, an S&P 500 universe, reconstructed benchmark and regime labels, and a simple transaction-cost model. Overall, weak signals can be useful, but only when they are used carefully around a strong benchmark.
