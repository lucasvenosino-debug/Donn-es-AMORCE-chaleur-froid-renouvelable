"""Fonctions de calcul transparentes. Besoins exprimés en énergie utile bâtiment."""
def _positive(v,n,zero=False):
    if v < 0 or (v == 0 and not zero): raise ValueError(f"{n} doit être {'>= 0' if zero else '> 0'}")
def annual_need_from_ratio(ratio_kwh_m2_year, floor_area_m2):
    _positive(ratio_kwh_m2_year,'ratio'); _positive(floor_area_m2,'surface'); return ratio_kwh_m2_year*floor_area_m2
def degree_day_adjustment(need_kwh,dju_project,dju_reference):
    for v,n in [(need_kwh,'besoin'),(dju_project,'DJU projet'),(dju_reference,'DJU référence')]: _positive(v,n)
    return need_kwh*dju_project/dju_reference
def generator_input_kwh(useful_need_kwh,seasonal_efficiency):
    _positive(useful_need_kwh,'besoin');
    if not 0 < seasonal_efficiency <= 1: raise ValueError('rendement doit être dans ]0,1]')
    return useful_need_kwh/seasonal_efficiency
def heat_pump_input_kwh(useful_need_kwh,seasonal_cop):
    _positive(useful_need_kwh,'besoin'); _positive(seasonal_cop,'SCOP'); return useful_need_kwh/seasonal_cop
def annual_energy_cost(energy_input_kwh,variable_price_eur_kwh,annual_fixed_charge_eur=0):
    for v,n in [(energy_input_kwh,'énergie'),(variable_price_eur_kwh,'prix'),(annual_fixed_charge_eur,'abonnement')]: _positive(v,n,True)
    return energy_input_kwh*variable_price_eur_kwh+annual_fixed_charge_eur
def annualized_capex(investment_eur,annual_interest_rate,lifetime_years):
    _positive(investment_eur,'investissement',True)
    if annual_interest_rate<0 or lifetime_years<=0: raise ValueError('taux >= 0 et durée > 0 requis')
    if annual_interest_rate==0: return investment_eur/lifetime_years
    i,n=annual_interest_rate,lifetime_years
    return investment_eur*i/(1-(1+i)**(-n))
def emissions_kgco2e(activity,factor_kgco2e_per_unit):
    _positive(activity,'activité',True); _positive(factor_kgco2e_per_unit,'facteur',True); return activity*factor_kgco2e_per_unit
