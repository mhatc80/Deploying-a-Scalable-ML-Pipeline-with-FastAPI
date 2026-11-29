# Model Card

## Model Details
Melissa M Hatcher created the model on 11/28/2026. It is a random forest classifier using the default hyperparameters, except for random_state=42, in scikit-learn 1.5.1.

## Intended Use
This model should be used to predict whether income exceeds 50K a year based on 1994 census data. It is intended for use by anyone looking to explore income classification. The model should not be used to make employment, lending or eligibility decisions about individuals.

## Training Data
The data was obtained from the UC Irvine Machine Learning Repository.
https://archive.ics.uci.edu/dataset/20/census+income

The original data set has 32,561 records, and missing values were indicated with a "?". A 67/33 split was used to separate the data into training and test sets. The training set included 21,815 records. No stratification was done. A One Hot Encoder was used on the categorical features, and a label binarizer was used on the labels.

## Evaluation Data
The model was evaluated using 33% of the original dataset, which is 10,746 records. The evaluation data was processed using the One Hot Encoder and label binarizer fitted on the training data.

## Metrics
The model was evaluated using precision, recall, and F1 score. The precision was 0.7211, recall was 0.6204, and F1 score was 0.6669.

## Ethical Considerations
Census datasets can undercount demographics and may not be representative of all characteristics of the population. The slice analysis revealed differences in model performance across demographic groups. For example, the F1 score for males was 0.6771 compared to 0.6039 for females. These differences warrant further investigation for potential bias.

## Caveats and Recommendations
The dataset represents historical census data that may not accurately represent current income patterns. Further evaluation using more recent and representative data is recommended before using the model for reasons beyond exploration.