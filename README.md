
# Predicting Neuronal Firing Rates: Biophysical vs. Machine Learning Models

**Michael Connors | Independent Computational Neuroscience Project | 2026**

**[Explore the interactive website](https://michaelaconnors.github.io/neuronal-firing/)**

## Overview

This project investigates how accurately neuronal firing rates can be predicted from electrophysiological measurements and the amplitude of a one-second current injection.

Using publicly available data from the Allen Institute for Brain Science, I developed and compared two modeling approaches:

1. **Biophysical model:** A leaky integrate-and-fire (LIF) model based on a simplified electrical description of the neuronal membrane
2. **Machine learning model:** A shallow, fully connected neural network implemented from scratch using Python and NumPy

## Dataset

The dataset contains 37,929 electrophysiological sweeps from 5,854 neurons across 1,288 mouse donors, with separate training, validation, and test partitions organized by donor.

## Results

On the full held-out test set, the neural network achieved an R² of 0.553 and an RMSE of 15.26 Hz.

On the common subset of 5,129 test sweeps, the neural network achieved an RMSE of 14.18 Hz compared with 22.99 Hz for the selected LIF model, a 38.3% reduction.

The comparison illustrates the predictive performance of these specific models, not a general superiority of machine learning over biophysical modeling.

## Explore the Project

The [interactive website](https://michaelaconnors.github.io/neuronal-firing/) includes:

- Biological motivation and experimental background
- An interactive model explorer
- Mathematical derivations of the LIF model and neural network
- Model evaluation, interpretation, and limitations

## Tools and Technologies

Python, NumPy, pandas, machine learning, electrophysiological data analysis, Quarto, HTML, CSS, and JavaScript

## Author

**Michael Connors**

[LinkedIn](https://www.linkedin.com/in/michael-a-connors) | [GitHub](https://github.com/michaelaconnors)
