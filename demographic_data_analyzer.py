import pandas as pd


def calculate_demographic_data(print_data=True):
    # Leer los datos
    df = pd.read_csv('adult.data.csv')
    rich = df['salary'] == '>50K'

    # Cantidad de personas por raza
    race_count = df['race'].value_counts()

    # Edad promedio de los hombres
    average_age_men = round(df.loc[df['sex'] == 'Male', 'age'].mean(), 1)

    # Porcentaje con licenciatura
    percentage_bachelors = round((df['education'] == 'Bachelors').mean() * 100, 1)

    # Ingresos >50K con y sin educación avanzada
    higher_education = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    higher_education_rich = round(rich[higher_education].mean() * 100, 1)
    lower_education_rich = round(rich[~higher_education].mean() * 100, 1)

    # Mínimo de horas semanales y porcentaje >50K entre quienes las trabajan
    min_work_hours = df['hours-per-week'].min()
    rich_percentage = round(rich[df['hours-per-week'] == min_work_hours].mean() * 100, 1)

    # País con mayor porcentaje de >50K
    by_country = rich.groupby(df['native-country']).mean() * 100
    highest_earning_country = by_country.idxmax()
    highest_earning_country_percentage = round(by_country.max(), 1)

    # Ocupación más común en India entre quienes ganan >50K
    india = df[rich & (df['native-country'] == 'India')]
    top_IN_occupation = india['occupation'].value_counts().idxmax()

    # DO NOT MODIFY BELOW THIS LINE

    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
        highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }