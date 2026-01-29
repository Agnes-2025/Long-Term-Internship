#Load the Data
housing<-read.csv(file.choose()
head(housing)
summary(housing)
str(housing)
install.packages("psych")
library(psych)
psych::describe(housing)

install.packages("ggplot2")
library(ggplot2)
#building the histogram
ggplot(housing,aes(housing[,6]))+
geom_histogram(aes(y=..density..),fill="blue")+
geom_density()
hist(houing[,6],col="green")
install.packages("reshape")
library(reshape)
meltdata<-melt(housing)
p<-ggplot(meltdata,ase(factor(variables),value))
p+geom_boxplot()+facet_wrap(-variable,scale="free")

install.packages("corrgram")
library(corrgram)
corrgram(housing, order=TRUE)
cor(housing)