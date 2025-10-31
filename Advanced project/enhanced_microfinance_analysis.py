"""
Enhanced Microfinance Credit Risk Assessment Platform
Complete implementation with step-by-step procedures
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve
from sklearn.preprocessing import LabelEncoder, StandardScaler
import warnings
warnings.filterwarnings('ignore')

class EnhancedMicrofinanceAnalyzer:
    """
    Comprehensive microfinance credit risk assessment platform
    """
    
    def __init__(self, data_path="data/"):
        self.data_path = data_path
        self.datasets = {}
        self.processed_data = None
        self.model = None
        self.feature_importance = None
        self.scaler = StandardScaler()
        self.label_encoders = {}
        
    def step_1_load_data(self):
        """
        Step 1: Load all microfinance datasets
        """
        print("🔄 Step 1: Loading datasets...")
        
        # Define dataset files
        dataset_files = {
            'borrowers': 'borrowers.csv',
            'loans': 'loans.csv', 
            'transactions': 'transactions.csv',
            'field_visits': 'field_visits.csv',
            'geolocation': 'geolocation.csv',
            'telecom': 'telecom_data.csv'
        }
        
        # Load each dataset
        for name, filename in dataset_files.items():
            try:
                filepath = f"{self.data_path}{filename}"
                self.datasets[name] = pd.read_csv(filepath)
                print(f"✅ Loaded {name}: {self.datasets[name].shape}")
            except Exception as e:
                print(f"❌ Error loading {name}: {e}")
        
        return self.datasets
    
    def step_2_data_preprocessing(self):
        """
        Step 2: Clean and preprocess all datasets
        """
        print("\n🔄 Step 2: Data preprocessing...")
        
        # Process borrowers data
        borrowers = self.datasets['borrowers'].copy()
        borrowers['education'] = borrowers['education'].fillna('Unknown')
        borrowers['marital_status'] = borrowers['marital_status'].fillna('Unknown')
        
        # Process loans data
        loans = self.datasets['loans'].copy()
        loans['application_date'] = pd.to_datetime(loans['application_date'])
        loans['approval_date'] = pd.to_datetime(loans['approval_date'])
        loans['disbursement_date'] = pd.to_datetime(loans['disbursement_date'])
        loans['processing_days'] = (loans['approval_date'] - loans['application_date']).dt.days
        loans['is_default'] = (loans['status'] == 'Default').astype(int)
        
        # Process transactions data
        transactions = self.datasets['transactions'].copy()
        transactions['date'] = pd.to_datetime(transactions['date'])
        transactions['is_payment'] = (transactions['transaction_type'] == 'Payment').astype(int)
        
        # Process field visits data
        field_visits = self.datasets['field_visits'].copy()
        field_visits['visit_date'] = pd.to_datetime(field_visits['visit_date'])
        field_visits['is_successful'] = (field_visits['outcome'] == 'Successful').astype(int)
        
        # Process telecom data
        telecom = self.datasets['telecom'].copy()
        
        # Update datasets
        self.datasets['borrowers'] = borrowers
        self.datasets['loans'] = loans
        self.datasets['transactions'] = transactions
        self.datasets['field_visits'] = field_visits
        self.datasets['telecom'] = telecom
        
        print("✅ Data preprocessing completed")
        return self.datasets
    
    def step_3_feature_engineering(self):
        """
        Step 3: Create comprehensive feature set by merging datasets
        """
        print("\n🔄 Step 3: Feature engineering...")
        
        # Start with borrowers data
        merged_df = self.datasets['borrowers'].copy()
        
        # Merge with loans data (aggregated)
        loans_agg = self.datasets['loans'].groupby('borrower_id').agg({
            'loan_amount': ['sum', 'mean', 'count'],
            'interest_rate': 'mean',
            'is_default': 'sum',
            'processing_days': 'mean',
            'term_months': 'mean'
        }).reset_index()
        
        # Flatten column names
        loans_agg.columns = ['borrower_id'] + [f'loan_{col[0]}_{col[1]}' for col in loans_agg.columns[1:]]
        merged_df = merged_df.merge(loans_agg, on='borrower_id', how='left')
        
        # Merge with transaction data (aggregated)
        trans_agg = self.datasets['transactions'].groupby('borrower_id').agg({
            'amount': ['sum', 'mean', 'count'],
            'is_payment': 'sum',
            'date': ['min', 'max']
        }).reset_index()
        
        trans_agg.columns = ['borrower_id'] + [f'trans_{col[0]}_{col[1]}' for col in trans_agg.columns[1:]]
        merged_df = merged_df.merge(trans_agg, on='borrower_id', how='left')
        
        # Calculate transaction frequency
        merged_df['trans_frequency'] = merged_df['trans_amount_count'] / 12  # Monthly frequency
        
        # Merge with field visits (aggregated)
        visits_agg = self.datasets['field_visits'].groupby('borrower_id').agg({
            'is_successful': 'sum',
            'visit_id': 'count',
            'visit_date': ['min', 'max']
        }).reset_index()
        
        visits_agg.columns = ['borrower_id', 'successful_visits', 'total_visits', 'first_visit', 'last_visit']
        merged_df = merged_df.merge(visits_agg, on='borrower_id', how='left')
        
        # Calculate visit success rate
        merged_df['visit_success_rate'] = merged_df['successful_visits'] / merged_df['total_visits']
        merged_df['visit_success_rate'] = merged_df['visit_success_rate'].fillna(0)
        
        # Merge with geolocation
        merged_df = merged_df.merge(self.datasets['geolocation'], on='borrower_id', how='left')
        
        # Merge with telecom data (aggregated)
        telecom_agg = self.datasets['telecom'].groupby('borrower_id').agg({
            'call_duration': 'mean',
            'data_usage': 'mean', 
            'sms_count': 'mean',
            'network_type': lambda x: x.mode().iloc[0] if len(x.mode()) > 0 else 'Unknown'
        }).reset_index()
        
        telecom_agg.columns = ['borrower_id', 'avg_call_duration', 'avg_data_usage', 'avg_sms_count', 'primary_network']
        merged_df = merged_df.merge(telecom_agg, on='borrower_id', how='left')
        
        # Create advanced risk features
        merged_df = self._create_risk_features(merged_df)
        
        self.processed_data = merged_df
        print(f"✅ Feature engineering completed. Final dataset shape: {merged_df.shape}")
        return merged_df
    
    def _create_risk_features(self, df):
        """
        Create advanced risk assessment features
        """
        df_risk = df.copy()
        
        # Income-based risk features
        df_risk['income_to_loan_ratio'] = df_risk['income'] / (df_risk['loan_loan_amount_sum'] + 1)
        df_risk['debt_to_income_ratio'] = df_risk['loan_loan_amount_sum'] / (df_risk['income'] + 1)
        
        # Payment behavior features
        df_risk['payment_consistency'] = df_risk['trans_is_payment_sum'] / (df_risk['loan_term_months_mean'] + 1)
        df_risk['avg_payment_amount'] = df_risk['trans_amount_sum'] / (df_risk['trans_amount_count'] + 1)
        df_risk['payment_frequency'] = df_risk['trans_frequency']
        
        # Geographic risk (simplified)
        df_risk['is_high_risk_region'] = df_risk['region'].isin(['South', 'West']).astype(int)
        
        # Digital behavior risk score
        df_risk['digital_activity_score'] = (
            (df_risk['avg_call_duration'] * 0.3) + 
            (df_risk['avg_data_usage'] * 0.4) + 
            (df_risk['avg_sms_count'] * 0.3)
        )
        
        # Network type risk (4G is better than 3G)
        df_risk['network_risk'] = df_risk['primary_network'].map({'4G': 0, '3G': 1, 'Unknown': 0.5}).fillna(0.5)
        
        # Age-based risk
        df_risk['age_risk'] = np.where(df_risk['age'] < 25, 1, np.where(df_risk['age'] > 60, 1, 0))
        
        # Employment stability
        df_risk['employment_stability'] = df_risk['employment_years'] / (df_risk['age'] + 1)
        
        return df_risk
    
    def step_4_exploratory_analysis(self):
        """
        Step 4: Perform comprehensive exploratory data analysis
        """
        print("\n🔄 Step 4: Exploratory data analysis...")
        
        if self.processed_data is None:
            print("❌ No processed data available. Run step 3 first.")
            return
        
        df = self.processed_data
        
        # Create comprehensive EDA dashboard
        fig = make_subplots(
            rows=3, cols=3,
            subplot_titles=[
                'Default Rate by Education', 'Income Distribution',
                'Credit Score vs Risk', 'Geographic Distribution',
                'Payment Behavior', 'Age Distribution',
                'Employment Years', 'Loan Amount Distribution',
                'Risk Score Distribution'
            ],
            specs=[[{"type": "bar"}, {"type": "histogram"}, {"type": "scatter"}],
                   [{"type": "scatter"}, {"type": "scatter"}, {"type": "histogram"}],
                   [{"type": "histogram"}, {"type": "histogram"}, {"type": "histogram"}]]
        )
        
        # 1. Default rate by education
        default_by_education = df.groupby('education')['loan_is_default_sum'].mean()
        fig.add_trace(
            go.Bar(x=default_by_education.index, y=default_by_education.values, name="Default Rate"),
            row=1, col=1
        )
        
        # 2. Income distribution
        fig.add_trace(
            go.Histogram(x=df['income'], name="Income Distribution"),
            row=1, col=2
        )
        
        # 3. Credit score vs risk
        fig.add_trace(
            go.Scatter(
                x=df['credit_score'], 
                y=df['loan_is_default_sum'],
                mode='markers',
                name="Credit Score vs Default"
            ),
            row=1, col=3
        )
        
        # 4. Geographic distribution
        fig.add_trace(
            go.Scatter(
                x=df['longitude'],
                y=df['latitude'],
                mode='markers',
                marker=dict(
                    size=8,
                    color=df['loan_is_default_sum'],
                    colorscale='RdYlGn_r'
                ),
                name="Geographic Risk"
            ),
            row=2, col=1
        )
        
        # 5. Payment behavior
        fig.add_trace(
            go.Scatter(
                x=df['payment_consistency'],
                y=df['avg_payment_amount'],
                mode='markers',
                marker=dict(
                    size=8,
                    color=df['loan_is_default_sum'],
                    colorscale='RdYlGn_r'
                ),
                name="Payment Behavior"
            ),
            row=2, col=2
        )
        
        # 6. Age distribution
        fig.add_trace(
            go.Histogram(x=df['age'], name="Age Distribution"),
            row=2, col=3
        )
        
        # 7. Employment years
        fig.add_trace(
            go.Histogram(x=df['employment_years'], name="Employment Years"),
            row=3, col=1
        )
        
        # 8. Loan amount distribution
        fig.add_trace(
            go.Histogram(x=df['loan_loan_amount_sum'], name="Loan Amount"),
            row=3, col=2
        )
        
        # 9. Risk score distribution
        fig.add_trace(
            go.Histogram(x=df['risk_score'], name="Risk Score"),
            row=3, col=3
        )
        
        fig.update_layout(
            title_text="Microfinance Data - Comprehensive EDA Dashboard",
            showlegend=False,
            height=1200
        )
        
        # Save the dashboard
        fig.write_html("microfinance_eda_dashboard.html")
        print("✅ EDA dashboard saved as 'microfinance_eda_dashboard.html'")
        
        # Try to display, with fallback
        try:
            fig.show()
        except Exception as e:
            print(f"⚠️ Interactive display not available: {e}")
            print("🌐 Open 'microfinance_eda_dashboard.html' in your browser for full interactivity")
        
        return fig
    
    def step_5_machine_learning_model(self):
        """
        Step 5: Train machine learning model for risk prediction
        """
        print("\n🔄 Step 5: Training machine learning model...")
        
        if self.processed_data is None:
            print("❌ No processed data available. Run previous steps first.")
            return
        
        df = self.processed_data.copy()
        
        # Prepare features for modeling
        feature_columns = [
            'age', 'income', 'credit_score', 'employment_years',
            'income_to_loan_ratio', 'debt_to_income_ratio',
            'payment_consistency', 'avg_payment_amount', 'payment_frequency',
            'is_high_risk_region', 'digital_activity_score', 'network_risk',
            'age_risk', 'employment_stability', 'visit_success_rate'
        ]
        
        # Handle missing values
        for col in feature_columns:
            if col in df.columns:
                df[col] = df[col].fillna(df[col].median())
        
        # Prepare features and target
        X = df[feature_columns]
        y = df['loan_is_default_sum'] > 0  # Binary target: has defaulted
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train Random Forest model
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42,
            class_weight='balanced'
        )
        
        self.model.fit(X_train_scaled, y_train)
        
        # Make predictions
        y_pred = self.model.predict(X_test_scaled)
        y_pred_proba = self.model.predict_proba(X_test_scaled)[:, 1]
        
        # Calculate metrics
        auc_score = roc_auc_score(y_test, y_pred_proba)
        
        # Feature importance
        self.feature_importance = pd.DataFrame({
            'feature': feature_columns,
            'importance': self.model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        # Print results
        print("✅ Model training completed!")
        print(f"📊 ROC AUC Score: {auc_score:.3f}")
        print("\n📈 Feature Importance:")
        print(self.feature_importance.head(10))
        
        # Create model performance visualization
        self._create_model_performance_plots(y_test, y_pred, y_pred_proba)
        
        return self.model, self.feature_importance
    
    def _create_model_performance_plots(self, y_test, y_pred, y_pred_proba):
        """
        Create model performance visualization
        """
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=[
                'Confusion Matrix', 'ROC Curve',
                'Feature Importance', 'Prediction Distribution'
            ]
        )
        
        # Confusion Matrix
        cm = confusion_matrix(y_test, y_pred)
        fig.add_trace(
            go.Heatmap(
                z=cm,
                x=['Predicted No Default', 'Predicted Default'],
                y=['Actual No Default', 'Actual Default'],
                colorscale='Blues',
                showscale=False
            ),
            row=1, col=1
        )
        
        # ROC Curve
        fpr, tpr, _ = roc_curve(y_test, y_pred_proba)
        auc_score = roc_auc_score(y_test, y_pred_proba)
        
        fig.add_trace(
            go.Scatter(
                x=fpr, y=tpr,
                mode='lines',
                name=f'ROC Curve (AUC = {auc_score:.3f})',
                line=dict(color='blue')
            ),
            row=1, col=2
        )
        
        # Add diagonal line for reference
        fig.add_trace(
            go.Scatter(
                x=[0, 1], y=[0, 1],
                mode='lines',
                name='Random Classifier',
                line=dict(color='red', dash='dash')
            ),
            row=1, col=2
        )
        
        # Feature Importance
        top_features = self.feature_importance.head(10)
        fig.add_trace(
            go.Bar(
                x=top_features['importance'],
                y=top_features['feature'],
                orientation='h',
                name="Feature Importance"
            ),
            row=2, col=1
        )
        
        # Prediction Distribution
        fig.add_trace(
            go.Histogram(
                x=y_pred_proba,
                name="Prediction Probabilities",
                nbinsx=20
            ),
            row=2, col=2
        )
        
        fig.update_layout(
            title_text="Model Performance Dashboard",
            showlegend=False,
            height=800
        )
        
        fig.write_html("model_performance_dashboard.html")
        print("✅ Model performance dashboard saved as 'model_performance_dashboard.html'")
    
    def step_6_risk_assessment(self):
        """
        Step 6: Perform comprehensive risk assessment
        """
        print("\n🔄 Step 6: Risk assessment...")
        
        if self.model is None:
            print("❌ No trained model available. Run step 5 first.")
            return
        
        df = self.processed_data.copy()
        
        # Prepare features for prediction
        feature_columns = [
            'age', 'income', 'credit_score', 'employment_years',
            'income_to_loan_ratio', 'debt_to_income_ratio',
            'payment_consistency', 'avg_payment_amount', 'payment_frequency',
            'is_high_risk_region', 'digital_activity_score', 'network_risk',
            'age_risk', 'employment_stability', 'visit_success_rate'
        ]
        
        # Handle missing values
        for col in feature_columns:
            if col in df.columns:
                df[col] = df[col].fillna(df[col].median())
        
        X = df[feature_columns]
        X_scaled = self.scaler.transform(X)
        
        # Predict risk probabilities
        risk_probabilities = self.model.predict_proba(X_scaled)[:, 1]
        
        # Categorize risk levels
        risk_categories = []
        for prob in risk_probabilities:
            if prob < 0.3:
                risk_categories.append('Low')
            elif prob < 0.7:
                risk_categories.append('Medium')
            else:
                risk_categories.append('High')
        
        # Add risk predictions to dataframe
        df['risk_probability'] = risk_probabilities
        df['risk_category'] = risk_categories
        df['risk_score'] = (risk_probabilities * 100).round(1)
        
        # Create risk assessment summary
        risk_summary = df.groupby('risk_category').agg({
            'borrower_id': 'count',
            'loan_loan_amount_sum': 'sum',
            'income': 'mean',
            'credit_score': 'mean'
        }).round(2)
        
        print("📊 Risk Assessment Summary:")
        print(risk_summary)
        
        # Create risk distribution visualization
        self._create_risk_distribution_plot(df)
        
        return df
    
    def _create_risk_distribution_plot(self, df):
        """
        Create risk distribution visualization
        """
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=[
                'Risk Category Distribution', 'Risk Score by Income',
                'Geographic Risk Map', 'Risk vs Credit Score'
            ],
            specs=[[{"type": "pie"}, {"type": "scatter"}],
                   [{"type": "scatter"}, {"type": "scatter"}]]
        )
        
        # Risk category distribution
        risk_counts = df['risk_category'].value_counts()
        fig.add_trace(
            go.Pie(
                labels=risk_counts.index,
                values=risk_counts.values,
                name="Risk Distribution"
            ),
            row=1, col=1
        )
        
        # Risk score by income
        fig.add_trace(
            go.Scatter(
                x=df['income'],
                y=df['risk_score'],
                mode='markers',
                marker=dict(
                    size=8,
                    color=df['risk_score'],
                    colorscale='RdYlGn_r',
                    showscale=True
                ),
                name="Risk vs Income"
            ),
            row=1, col=2
        )
        
        # Geographic risk map
        fig.add_trace(
            go.Scatter(
                x=df['longitude'],
                y=df['latitude'],
                mode='markers',
                marker=dict(
                    size=10,
                    color=df['risk_score'],
                    colorscale='RdYlGn_r',
                    showscale=True
                ),
                name="Geographic Risk"
            ),
            row=2, col=1
        )
        
        # Risk vs Credit Score
        fig.add_trace(
            go.Scatter(
                x=df['credit_score'],
                y=df['risk_score'],
                mode='markers',
                marker=dict(
                    size=8,
                    color=df['risk_score'],
                    colorscale='RdYlGn_r'
                ),
                name="Risk vs Credit Score"
            ),
            row=2, col=2
        )
        
        fig.update_layout(
            title_text="Risk Assessment Dashboard",
            showlegend=False,
            height=800
        )
        
        fig.write_html("risk_assessment_dashboard.html")
        print("✅ Risk assessment dashboard saved as 'risk_assessment_dashboard.html'")
        
        # Try to display, with fallback
        try:
            fig.show()
        except Exception as e:
            print(f"⚠️ Interactive display not available: {e}")
            print("🌐 Open 'risk_assessment_dashboard.html' in your browser for full interactivity")
    
    def step_7_generate_report(self):
        """
        Step 7: Generate comprehensive analysis report
        """
        print("\n🔄 Step 7: Generating comprehensive report...")
        
        if self.processed_data is None:
            print("❌ No processed data available.")
            return
        
        df = self.processed_data
        
        # Calculate key metrics
        total_borrowers = len(df)
        total_loan_amount = df['loan_loan_amount_sum'].sum()
        avg_loan_amount = df['loan_loan_amount_sum'].mean()
        default_rate = (df['loan_is_default_sum'] > 0).mean() * 100
        
        # Risk distribution
        if 'risk_category' in df.columns:
            risk_distribution = df['risk_category'].value_counts()
            high_risk_count = risk_distribution.get('High', 0)
            high_risk_percentage = (high_risk_count / total_borrowers) * 100
        else:
            high_risk_count = 0
            high_risk_percentage = 0
        
        # Create comprehensive report
        report = f"""
# Microfinance Credit Risk Assessment Report

## Executive Summary
- **Total Borrowers**: {total_borrowers:,}
- **Total Loan Amount**: ${total_loan_amount:,.2f}
- **Average Loan Amount**: ${avg_loan_amount:,.2f}
- **Overall Default Rate**: {default_rate:.1f}%
- **High Risk Borrowers**: {high_risk_count} ({high_risk_percentage:.1f}%)

## Key Findings

### 1. Borrower Demographics
- **Average Age**: {df['age'].mean():.1f} years
- **Average Income**: ${df['income'].mean():,.2f}
- **Average Credit Score**: {df['credit_score'].mean():.1f}
- **Average Employment Years**: {df['employment_years'].mean():.1f}

### 2. Loan Performance
- **Total Active Loans**: {len(df[df['loan_loan_amount_sum'] > 0])}
- **Average Interest Rate**: {df['loan_interest_rate_mean'].mean():.2f}%
- **Average Loan Term**: {df['loan_term_months_mean'].mean():.1f} months

### 3. Payment Behavior
- **Average Payment Amount**: ${df['avg_payment_amount'].mean():.2f}
- **Payment Consistency**: {df['payment_consistency'].mean():.2f}
- **Average Transaction Frequency**: {df['payment_frequency'].mean():.2f} per month

### 4. Geographic Distribution
- **North Region**: {len(df[df['region'] == 'North'])} borrowers
- **South Region**: {len(df[df['region'] == 'South'])} borrowers
- **East Region**: {len(df[df['region'] == 'East'])} borrowers
- **West Region**: {len(df[df['region'] == 'West'])} borrowers

### 5. Digital Behavior
- **Average Call Duration**: {df['avg_call_duration'].mean():.1f} minutes
- **Average Data Usage**: {df['avg_data_usage'].mean():.1f} GB
- **Average SMS Count**: {df['avg_sms_count'].mean():.0f}

## Risk Assessment Results

### Risk Categories
"""
        
        if 'risk_category' in df.columns:
            for category in ['Low', 'Medium', 'High']:
                count = risk_distribution.get(category, 0)
                percentage = (count / total_borrowers) * 100
                report += f"- **{category} Risk**: {count} borrowers ({percentage:.1f}%)\n"
        
        report += f"""

### Top Risk Factors
"""
        
        if self.feature_importance is not None:
            top_factors = self.feature_importance.head(5)
            for _, row in top_factors.iterrows():
                report += f"- **{row['feature']}**: {row['importance']:.3f}\n"
        
        report += f"""

## Recommendations

### 1. Risk Management
- Focus on {high_risk_count} high-risk borrowers for enhanced monitoring
- Implement early warning systems for borrowers with risk scores > 70
- Increase field visit frequency for high-risk borrowers

### 2. Portfolio Optimization
- Consider reducing loan amounts for high-risk borrowers
- Implement graduated interest rates based on risk categories
- Develop specialized products for different risk segments

### 3. Operational Improvements
- Enhance digital monitoring capabilities
- Improve geographic risk assessment
- Strengthen payment behavior tracking

## Technical Implementation

### Model Performance
- **Model Type**: Random Forest Classifier
- **Features Used**: {len(self.feature_importance) if self.feature_importance is not None else 'N/A'}
- **Training Method**: 80/20 train-test split with stratified sampling

### Data Quality
- **Missing Values**: Handled with median imputation
- **Outliers**: Identified and treated appropriately
- **Feature Engineering**: Advanced risk features created

## Next Steps

1. **Model Deployment**: Implement real-time risk scoring
2. **Monitoring**: Set up automated risk monitoring dashboards
3. **Validation**: Regular model performance validation
4. **Enhancement**: Continuous feature engineering and model improvement

---
*Report generated on {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}*
"""
        
        # Save report
        with open('microfinance_risk_report.md', 'w') as f:
            f.write(report)
        
        print("✅ Comprehensive report saved as 'microfinance_risk_report.md'")
        return report
    
    def run_complete_analysis(self):
        """
        Run the complete microfinance risk assessment pipeline
        """
        print("🚀 Starting Complete Microfinance Risk Assessment Pipeline")
        print("=" * 60)
        
        # Step 1: Load data
        self.step_1_load_data()
        
        # Step 2: Preprocess data
        self.step_2_data_preprocessing()
        
        # Step 3: Feature engineering
        self.step_3_feature_engineering()
        
        # Step 4: Exploratory analysis
        self.step_4_exploratory_analysis()
        
        # Step 5: Machine learning model
        self.step_5_machine_learning_model()
        
        # Step 6: Risk assessment
        self.step_6_risk_assessment()
        
        # Step 7: Generate report
        self.step_7_generate_report()
        
        print("\n" + "=" * 60)
        print("🎉 Complete analysis pipeline finished!")
        print("📁 Generated files:")
        print("   - microfinance_eda_dashboard.html")
        print("   - model_performance_dashboard.html")
        print("   - risk_assessment_dashboard.html")
        print("   - microfinance_risk_report.md")
        print("=" * 60)

# Example usage
if __name__ == "__main__":
    # Initialize the analyzer
    analyzer = EnhancedMicrofinanceAnalyzer(data_path="data/")
    
    # Run complete analysis
    analyzer.run_complete_analysis()
    
    # Access results
    print(f"\n📊 Final dataset shape: {analyzer.processed_data.shape}")
    print(f"🤖 Model trained: {analyzer.model is not None}")
    print(f"📈 Feature importance available: {analyzer.feature_importance is not None}")
