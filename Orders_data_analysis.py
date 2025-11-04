import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
df=pd.read_excel("C:/Users/spard/OneDrive/Documents/soham/excel/XLSX/Orders_Dataset.xlsx")
def weekday_end(w):
    if w>4:
        return 'WeekEnd'        
    else:
        return 'WeekDay'    
df['Year']=df['Order Date'].dt.year
df['Order_Date_Weekday_Num']=df['Order Date'].dt.day_of_week
df['WeekDay_WeekEnd']=df['Order_Date_Weekday_Num'].apply(weekday_end)
df['Quarter']=df['Order Date'].dt.quarter
df['Weekday'] = df['Order Date'].dt.day_name()
df['Month_Num'] = df['Order Date'].dt.month
df['Month']=df['Order Date'].dt.month_name()


#monthlist
month_list=df['Order Date'].dt.month_name().unique().tolist()
month_list.sort()
month_list.insert(0,'OverAll')

#regionlist
region_list=df['Region'].unique().tolist()
region_list.sort()
region_list.insert(0,'OverAll')

#legends
legend_list=['Year','Quarter','Ship Mode','Segment','Region','Category','WeekDay_WeekEnd']
legend_list.sort()
month=st.sidebar.selectbox("Month",month_list)
region=st.sidebar.selectbox("Region",region_list)
legend=st.sidebar.selectbox("Legends",legend_list)



col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    st.title('Orders Data Analysis')
# st.write(df.head())
col1, col2, col3, col4, col5, col6=st.columns(6)
with col1:
    if month!='OverAll' and region!='OverAll':
        total_sale=sum(df[df["Order Date"].dt.month_name()==month][df['Region']==region]["Sales"])
    elif month=='OverAll' and region!='OverAll':
        total_sale=sum(df[df['Region']==region]["Sales"])
    elif month!='OverAll' and region=='OverAll':
        total_sale=sum(df[df["Order Date"].dt.month_name()==month]["Sales"])
    else: 
        total_sale=sum(df["Sales"])
        # st.write(f'### {sum(df["Sales"])/1_000_000:.2f} M\n#### Total Sales ')
    
        
    if total_sale>1_000_000:
        total_sale/=1_000_000
        total_sale=f"{total_sale:.2f} M"
    elif total_sale>1_000:
        total_sale/=1_000
        total_sale=f"{total_sale:.2f} K"
        
    st.write(f'### {total_sale}\n#### Total Sales ')
with col2:
    if month=='OverAll' and region=='OverAll':
        total_profit=sum(df["Profit"])
    elif month!='OverAll' and region=='OverAll':
        total_profit=sum(df[df["Order Date"].dt.month_name()==month]["Profit"])
    elif month=='OverAll' and region!='OverAll':
        total_profit=sum(df[df["Region"]==region]["Profit"])
    else:
        total_profit=sum(df[df["Region"]==region][df["Order Date"].dt.month_name()==month]["Profit"])
    
    if total_profit>1_000:
        total_profit/=1_000
        total_profit=f"{total_profit:.2f} K"
    else:
        total_profit=f"{total_profit:.2f}"
    
    st.write(f'### {total_profit}\n#### Total Profit ')


with col3:
    if month=='OverAll' and region=='OverAll':
        st.write(f'### {sum(df["Quantity"])/1_000:.2f} K\n#### Quantity Sold ')
    elif month!='OverAll' and region=='OverAll':
        st.write(f'### {sum(df[df["Order Date"].dt.month_name()==month]["Quantity"])/1_000 :.2f} K\n#### Quantity Sold ')
    elif month=='OverAll' and region!='OverAll':
        st.write(f'### {sum(df[df["Region"]==region]["Quantity"])/1_000 :.2f} K\n#### Quantity Sold ')
    else:
        st.write(f'### {sum(df[df["Region"]==region][df["Order Date"].dt.month_name()==month]["Quantity"])/1_000 :.2f} K\n#### Quantity Sold ')

with col4:
    if month=='OverAll' and region=='OverAll':
        st.write(f'### {np.average(df["Discount"]):.2f} \n#### Average Discount  ')
    elif month!='OverAll' and region=='OverAll':
        st.write(f'### {np.average(df[df["Order Date"].dt.month_name()==month]["Discount"]) :.2f} \n#### Average Discount  ')
    elif month=='OverAll' and region!='OverAll':
        st.write(f'### {np.average(df[df["Region"]==region]["Discount"]) :.2f} \n#### Average Discount  ')
    else:
        st.write(f'### {np.average(df[df["Region"]==region][df["Order Date"].dt.month_name()==month]["Discount"]) :.2f} \n#### Average Discount  ')

with col5:
    if month=='OverAll' and region=='OverAll':
        # s=len(df["Customer ID"].unique().tolist())
        st.write(f'### {len(df["Customer ID"].unique().tolist())} \n#### Total Customers ')
    elif month!='OverAll' and region=='OverAll':
        st.write(f'### {len(df[df["Order Date"].dt.month_name()==month]["Customer ID"].unique().tolist())} \n#### Total Customers ')
    elif month=='OverAll' and region!='OverAll':
        st.write(f'### {len(df[df["Region"]==region]["Customer ID"].unique().tolist())}\n#### Total Customers ')
    else:
        st.write(f'### {len(df[df["Region"]==region][df["Order Date"].dt.month_name()==month]["Customer ID"].unique().tolist())} \n#### Total Customers ')

with col6:
    if month=='OverAll' and region=='OverAll':
        st.write(f'### {len(df["Order ID"].unique().tolist())} \n#### Total Orders ')
    elif month!='OverAll' and region=='OverAll':
        st.write(f'### {len(df[df["Order Date"].dt.month_name()==month]["Order ID"].unique().tolist())} \n#### Total Orders ')
    elif month=='OverAll' and region!='OverAll':
        st.write(f'### {len(df[df["Region"]==region]["Order ID"].unique().tolist())}\n#### Total Orders ')
    else:
        st.write(f'### {len(df[df["Region"]==region][df["Order Date"].dt.month_name()==month]["Order ID"].unique().tolist())}\n#### Total Orders ')

def analysis(df,sp):

    col1, col2=st.columns(2)
    with col1:
        if month=='OverAll' and region=='OverAll':
            state_sales = df.groupby(['State', legend], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        elif month!='OverAll' and region=='OverAll':
            state_sales = df[df["Order Date"].dt.month_name()==month].groupby(['State', legend], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        elif month=='OverAll' and region!='OverAll':
            state_sales = df[df['Region']==region].groupby(['State', legend], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        else:
            state_sales = df[df['Region']==region][df["Order Date"].dt.month_name()==month].groupby(['State',legend], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        f=px.bar(state_sales,x='State', y=sp, color=legend,title=f'State-wise {sp} Distribution by {legend}')
        st.plotly_chart(f, use_container_width=True)
    with col2:
        if month=='OverAll' and region=='OverAll':
            data=df.groupby(['Year',legend] if legend!='Year' else ['Year'], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        elif month!='OverAll' and region=='OverAll':
            data=df[df["Order Date"].dt.month_name()==month].groupby(['Year',legend] if legend!='Year' else ['Year'], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        elif month=='OverAll' and region!='OverAll':
            data=df[df['Region']==region].groupby(['Year',legend] if legend!='Year' else ['Year'], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        else:
            data=df[df['Region']==region][df["Order Date"].dt.month_name()==month].groupby(['Year',legend] if legend!='Year' else ['Year'], as_index=False)[sp].sum().sort_values(sp, ascending=False)


        fig = px.bar(data, x='Year', y=sp, color=legend, barmode='group',title=f'Year-wise {sp} Distribution by {legend}')
        st.plotly_chart(fig, use_container_width=True)
        
    col1, col2=st.columns(2)
    with col1:
        if month=='OverAll' and region=='OverAll':
            data=df.groupby(['Segment',legend] if legend!='Segment' else ['Segment'], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        elif month!='OverAll' and region=='OverAll':
            data=df[df["Order Date"].dt.month_name()==month].groupby(['Segment',legend] if legend!='Segment' else ['Segment'], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        elif month=='OverAll' and region!='OverAll':
            data=df[df['Region']==region].groupby(['Segment',legend] if legend!='Segment' else ['Segment'], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        else:
            data=df[df['Region']==region][df["Order Date"].dt.month_name()==month].groupby(['Segment',legend] if legend!='Segment' else ['Segment'], as_index=False)[sp].sum().sort_values(sp, ascending=False)

        f=px.line(data,x='Segment',y=sp, color=legend,title=f'Segment-wise {sp} Distribution by {legend}') if legend!='Segment' else px.line(data,x='Segment',y=sp,title=f'Segment-wise {sp} Distribution')
        st.plotly_chart(f, use_container_width=True)
    with col2:
        if month=='OverAll' and region=='OverAll':
            data=df.groupby(['Ship Mode',legend] if legend!='Ship Mode' else ['Ship Mode'], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        elif month!='OverAll' and region=='OverAll':
            data=df[df["Order Date"].dt.month_name()==month].groupby(['Ship Mode',legend] if legend!='Ship Mode' else ['Ship Mode'], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        elif month=='OverAll' and region!='OverAll':
            data=df[df['Region']==region].groupby(['Ship Mode',legend] if legend!='Ship Mode' else ['Ship Mode'], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        else:
            data=df[df['Region']==region][df["Order Date"].dt.month_name()==month].groupby(['Ship Mode',legend] if legend!='Ship Mode' else ['Ship Mode'], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        fig=px.line(data,x='Ship Mode',y=sp,color=legend,title=f'Ship Mode-wise {sp} Distribution by {legend}') if legend!='Ship Mode' else px.line(data,x='Ship Mode',y=sp,title=f'Ship Mode-wise {sp} Distribution')
        st.plotly_chart(fig, use_container_width=True)

        
    col1, col2=st.columns(2)
    with col1:
        if month=='OverAll' and region=='OverAll':
            data=df.groupby([ 'Sub-Category',legend], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        elif month!='OverAll' and region=='OverAll':
            data=df[df["Order Date"].dt.month_name()==month].groupby([ 'Sub-Category',legend], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        elif month=='OverAll' and region!='OverAll':
            data=df[df['Region']==region].groupby([ 'Sub-Category',legend], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        else:
            data=df[df['Region']==region][df["Order Date"].dt.month_name()==month].groupby(['Sub-Category',legend], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        fig=px.bar(data,x='Sub-Category',y=sp,color=legend, barmode='group',title=f'Sub-Category-wise {sp} Distribution by {legend}')
        st.plotly_chart(fig, use_container_width=True)


    with col2:
        if month=='OverAll' and region=='OverAll':
            pivot_df =pd.pivot_table(df, values=sp, index=['Product Name','Sub-Category'], columns=legend, aggfunc='sum',fill_value=0).round(2)
        elif month!='OverAll' and region=='OverAll':
            pivot_df =pd.pivot_table(df[df["Order Date"].dt.month_name()==month], values=sp, index=['Product Name','Sub-Category'], columns=legend, aggfunc='sum',fill_value=0).round(2)
        elif month=='OverAll' and region!='OverAll':
            pivot_df =pd.pivot_table(df[df['Region']==region], values=sp, index=['Product Name','Sub-Category'], columns=legend, aggfunc='sum',fill_value=0).round(2)
        else:
            pivot_df =pd.pivot_table(df[df['Region']==region][df["Order Date"].dt.month_name()==month], values=sp, index=['Product Name','Sub-Category'], columns=legend, aggfunc='sum',fill_value=0).round(2)

        
        pivot_df[f'Total {sp}'] = pivot_df.sum(axis=1).round(2)
        pivot_df = pivot_df.sort_values(f'Total {sp}', ascending=False)
        st.write(f"Top 10 Products by {legend}\n ")
        st.write(pivot_df.head(10))

    col1, col2=st.columns(2)
    with col1:
        if month=='OverAll' and region=='OverAll':
            fig = px.pie(df, values=sp, names=legend,title=f'{sp} Distribution by {legend}')
            st.plotly_chart(fig, use_container_width=True)

        elif month!='OverAll' and region=='OverAll':
            fig = px.pie(df[df["Order Date"].dt.month_name()==month], values=sp, names=legend,title=f'{sp} Distribution by {legend}')
            st.plotly_chart(fig, use_container_width=True)

        elif month=='OverAll' and region!='OverAll':
            fig = px.pie(df[df['Region']==region], values=sp, names=legend,title=f'{sp} Distribution by {legend}')
            st.plotly_chart(fig, use_container_width=True)

        else:
            fig = px.pie(df[df['Region']==region][df["Order Date"].dt.month_name()==month], values=sp, names=legend,title=f'{sp} Distribution by {legend}')
            st.plotly_chart(fig, use_container_width=True)

    with col2:
        if month=='OverAll' and region=='OverAll':
            data=df.groupby([ "Weekday",legend], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        elif month!='OverAll' and region=='OverAll':
            data=df[df["Order Date"].dt.month_name()==month].groupby([ "Weekday",legend], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        elif month=='OverAll' and region!='OverAll':
            data=df[df['Region']==region].groupby([ "Weekday",legend], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        else:
            data=df[df['Region']==region][df["Order Date"].dt.month_name()==month].groupby(["Weekday",legend], as_index=False)[sp].sum().sort_values(sp, ascending=False)
        fig=px.bar(data,x="Weekday",y=sp,color=legend, barmode='group',title=f'Day-wise {sp} Distribution by {legend}')
        st.plotly_chart(fig, use_container_width=True)

def mom_qoq_yoy_analysis(df,sp):
    def mom_qoq_yoy_analysis(df,mqy):
        if month=='OverAll' and region=='OverAll':
            yearly_sale=df.groupby(([legend, 'Month_Num', mqy] if mqy=='Month' else [legend,mqy]) if legend!=mqy else [mqy])[sp].sum().reset_index().sort_values([ legend,'Month_Num'] if mqy=='Month' else [mqy,legend])
        elif month!='OverAll' and region=='OverAll':
            yearly_sale=df[df["Order Date"].dt.month_name()==month].groupby(([legend, 'Month_Num', mqy] if mqy=='Month' else [legend,mqy]) if legend!=mqy else [mqy])[sp].sum().reset_index().sort_values([ legend,'Month_Num'] if mqy=='Month' else [mqy,legend])
        elif month=='OverAll' and region!='OverAll':
            yearly_sale=df[df['Region']==region].groupby(([legend, 'Month_Num', mqy] if mqy=='Month' else [legend,mqy]) if legend!=mqy else [mqy])[sp].sum().reset_index().sort_values([ legend,'Month_Num'] if mqy=='Month' else [mqy,legend])
        else:
            yearly_sale=df[df['Region']==region][df["Order Date"].dt.month_name()==month].groupby(([legend, 'Month_Num', mqy] if mqy=='Month' else [legend,mqy]) if legend!=mqy else [mqy])[sp].sum().reset_index().sort_values([ legend,'Month_Num'] if mqy=='Month' else [mqy,legend])

        v='YoY %' if mqy=='Year' else ('MoM %' if mqy=='Month' else 'QoQ %')
        yearly_sale[v] = yearly_sale.groupby(legend)[sp].pct_change() * 100 if legend!=mqy else yearly_sale[sp].pct_change() * 100
        fig=px.bar(yearly_sale[yearly_sale[mqy]!=yearly_sale[mqy].min()],x=mqy,y=v,color=legend, barmode='group' , title=f'{mqy} over {mqy} {sp} by {legend}') if mqy!='Month' else px.bar(yearly_sale[len(df[legend].unique()):],x=mqy,y=v,color=legend, barmode='group' , title=f'{mqy} over {mqy} {sp} by {legend}') 
        st.plotly_chart(fig, use_container_width=True)
    for i in ['Month','Quarter','Year']:
        mom_qoq_yoy_analysis(df,i)
    
     
if "selected_analysis" not in st.session_state:
    st.session_state.selected_analysis = None

# Sidebar Buttons
if st.sidebar.button("Sales Analysis"):
    st.session_state.selected_analysis = "Sales"

if st.sidebar.button("Profit Analysis"):
    st.session_state.selected_analysis = "Profit"
if st.sidebar.button("MoM QoQ YoY Sales Analysis"):
    st.session_state.selected_analysis = "MoM QoQ YoY Sales"
if st.sidebar.button("MoM QoQ YoY Profit Analysis"):
    st.session_state.selected_analysis = "MoM QoQ YoY Profit"

# Display the corresponding analysis (if selected)
if st.session_state.selected_analysis == "Sales":
    analysis(df, "Sales")
elif st.session_state.selected_analysis == "Profit":
    analysis(df, "Profit")
elif st.session_state.selected_analysis == "MoM QoQ YoY Sales":
    mom_qoq_yoy_analysis(df,'Sales')    
elif st.session_state.selected_analysis == "MoM QoQ YoY Profit":
    mom_qoq_yoy_analysis(df,'Profit')    

