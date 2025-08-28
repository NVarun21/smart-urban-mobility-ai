# Simple baseline: plot the demand series for a single stop and fit a naive forecast
# Run inside R
library(forecast)
library(ggplot2)

df <- read.csv('data/demand_sample.csv')
a <- subset(df, stop_id=='A')
tsA <- ts(a$expected_demand, frequency=1)
fit <- auto.arima(tsA)
fc <- forecast(fit, h=3)
print(fc)
png('data/stopA_forecast.png'); plot(fc); dev.off()
