
import base64 
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
from sympy import symbols, sympify, integrate, lambdify
##############################################
##############################################
#################################################################
#################################################################
st.title("🧮 SS AI Lab's Integral Computation and Comparision Window") 
#################################################################
#################################################################
st.sidebar.header("Inputs")
FFF_str =st.sidebar.text_input(
    "Define the function in terms of variable $f(x)$ (use Python syntax, e.g., 'x**2', 'sin(x)', 'exp(x)')",
    value="x**2")
try:
    FFF = FFF_str
    st.markdown(f"**Entered Function :** `{FFF}`")
except Exception as e:
    st.error(f"Invalid function input: {e}")

x = symbols('x') 
try:
    # sympify() securely converts the string into a SymPy expression object.
    function_expr = sympify(FFF)
except (SyntaxError, TypeError) as e:
    print(f"\n❌ ERROR: The function input is invalid or contains an unknown symbol. Details: {e}")
    # Exit gracefully if parsing fails
    exit() 
#################################################################
#################################################################
# --- Input Section (Sidebar) ---

LLL = st.sidebar.number_input("Enter the Value of Lower Limit ($LL$)", value=-1.0, format="%.2f")
UUU = st.sidebar.number_input( "Enter the Value of Upper Limit ($UL$)",value=1.0, format="%.2f")
No_Interval_ = st.sidebar.slider("Enter the number of intervals :", min_value=10, max_value=25000, value=100)
No_Interval  = int(No_Interval_)
# Button to trigger the calculation
calculate_button = st.sidebar.button("Calculate Integral")
################################################################
################################################################

analytical_integral = integrate(function_expr, x) 
# print(f"\n✅ Input Function (f(x)): {function_expr}")
# print(f"➡️ Analytical Indefinite Integral (∫f(x)dx): {analytical_integral}") 
f_callable = lambdify(x, function_expr, 'numpy')
######################################################### 

### how analytical integral is varrying from numerical integral 
def funf(A):
    y = f_callable(A)
    return y 

def integrate_analytical_f(ll,ul): 
    try:
        Area = integrate(function_expr, (x, LLL, UUU))
        return Area
    except Exception as e:
        return f"Error: {e}"
      

def integrate_numerical_f(ll,ul,no_int): 
    X_grid = np.linspace(ll,ul,no_int) 
    l_avg  = (ul-ll)/no_int  
    # print(len(X_grid), X_grid[0],X_grid[-1]) 
    Ls,Bs = [],[] 
    for i in range(len(X_grid)-1):
        htm   = funf(X_grid[i]) 
        htmp1 = funf(X_grid[i+1]) 
        h_avg = 0.5*(htm+htmp1) 
        Ls.append(l_avg) 
        Bs.append(h_avg) 
    Area = 0 
    for j in range(len(Ls)):
        temp = Ls[j]*Bs[j] 
        Area += temp 
    return Area 
#################################################################
################# Background image selection ####################
#################################################################
### Function to convert local image to base64 string
def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

### Provide your local image path (e.g., Indian flag)
local_image_path = "MK.png"  # or "flag.png"

### Get base64 string
base64_img = get_base64_image(local_image_path)

### Inject custom CSS with base64-encoded image
st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{base64_img}");
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
        background-position: center;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

if calculate_button:
    try:
        # Ensure limits are ordered for correct integration
        if UUU > LLL:
            st.warning("Lower limit (a) must be less than or equal to the upper limit (b). Swapping them...")
            UUU, LLL = LLL, UUU 

        Area_by_analytic = integrate_analytical_f(LLL,UUU)  
        Area_by_numeric  = integrate_numerical_f(LLL,UUU,No_Interval) 
        Integral_Error_ = float(Area_by_analytic) - float(Area_by_numeric) 
        Integral_Error  = round(Integral_Error_,4)   
         
        # Check if calculations returned an error string
        if isinstance(Area_by_numeric, str) or isinstance(Area_by_numeric, str):
            st.error(f"Error during calculation. Check your function input. Analytical Error: {Area_by_numeric}. Numerical Error: {Area_by_numeric}")
        else:
            error_diff = abs(Area_by_numeric - Area_by_numeric)

            # 2. Display Results in a Table
            st.header("Results Summary")
            
            data = {
                "Method": ["Analytical Value", "Numerical Value (N={})".format(No_Interval), "Absolute Error"],
                "Value": [
                    f"{Area_by_numeric:.6f}", 
                    f"{Area_by_numeric:.6f}", 
                    f"{error_diff:.6e}" # Scientific notation for error
                ]
            }
            
            # Display results using st.dataframe or st.table (table is simpler for small data)
            st.table(data) 
            #################################################################################
            ################################################################################# 
            plot_x = np.linspace(LLL, UUU, No_Interval)
            plot_y = funf(plot_x)
            plot_y0 = plot_y*0.0 
            scale_view = 1.5
            xliml, xlimu = max(plot_x)*(-scale_view), max(plot_x)*scale_view  
            yliml, ylimu = max(plot_y)*(-scale_view), max(plot_y)*scale_view
            bound_llx, bound_lly = [plot_x[0],plot_x[0]],[0,plot_y[0]] 
            bound_ulx, bound_uly = [plot_x[-1],plot_x[-1]],[0,plot_y[-1]]
            bound_hrx,bound_hry  = [plot_x[0],plot_x[-1]],[0,0]

            clr = np.random.choice(["crimson","teal","coral","olive","grey"]) 
            clr1 =  np.random.choice(["crimson","teal","coral","olive","grey"]) 
            #################################################################################
            fig, ax = plt.subplots(figsize=(12,9))
            ax.plot(plot_x, plot_y, label=f"Function: ${FFF}$", color=clr, linewidth=2.0)
            ax.plot(bound_llx, bound_lly, color=clr, linewidth=2.0, linestyle='--')
            ax.plot(bound_ulx, bound_uly, color=clr, linewidth=2.0, linestyle='--')
            ax.plot(bound_hrx, bound_hry, color=clr, linewidth=2.0, linestyle='--')
            ax.fill_between(plot_x, plot_y, plot_y0, color=clr, hatch='x', alpha=0.2, label='Integrated Area') 
            ax.set_xlabel('X-axis (units)')
            ax.set_ylabel('Y-axis (units)')
            ax.set_title('Comparison b/w Analytical and Numerical Integration', fontsize=16)
            text_0 = f"Analytical Integral: {analytical_integral} Value: {Area_by_analytic:.4f}"
            text_1 = f"Numerical Integral Value (N={No_Interval}): {Area_by_numeric:.4f}"
            text_2 = f"Integral Error: {Integral_Error:.2e}" 
            tx1,ty1  = xliml+(0.8*max(plot_x)),yliml+(0.3*max(plot_y))
            tx2,ty2  = xliml+(0.8*max(plot_x)),yliml+(0.2*max(plot_y))
            tx3,ty3  = xliml+(0.8*max(plot_x)),yliml+(0.1*max(plot_y))
            ax.text(tx1,ty1, text_0, transform=ax.transData, fontsize=10, verticalalignment='top') 
            ax.text(tx2,ty2, text_1, transform=ax.transData, fontsize=10, verticalalignment='top') 
            ax.text(tx3,ty3, text_2, transform=ax.transData, fontsize=10, verticalalignment='top') 
            ax.set_xlim(xliml, xlimu) 
            ax.set_ylim(yliml, ylimu) 
            ax.grid(color=clr1, linestyle='--', linewidth=0.8) 
            ax.axhline(y=0, color='grey', linewidth=1.5)
            ax.axvline(x=0, color='grey', linewidth=1.5) 
            ax.legend(loc='best') 
            if fig is not None:
                # Use st.pyplot to display the Matplotlib figure
                st.pyplot(fig)
            else:
                st.error("Could not generate plot. Check your function input.") 

    except Exception as e:
        st.error(f"An unexpected error occurred: {e}")
if not calculate_button:
    st.info("Enter the function and limits in the sidebar and click 'Calculate Integral' to view results.")
  # st.success(f"Result: {result}")
####################################################
####################################################

