import utils.clients
import utils.http_session
import utils.transport
import utils.session
import streamlit as st


def convert_units(val, unit_from, unit_to):
    conversions = {
        # length
        "meter_kilometer": 0.001,  # 1 meter = 0.001 kilometer
        "kilometer_meter": 1000,  # 1 kilometer = 1000 meter
        # weight
        "gram_kilogram": 0.001,  # 1 gram = 0.001 kilogram
        "kilogram_gram": 1000,  # 1 kilogram = 1000 gram
        # time
        "second_minute": 1 / 60,  # 1 second = 1/60 minute
        "second_hour": 1 / 3600,  # 1 second = 1/3600 hour
        "minute_second": 60,  # 1 minute = 60 second
        "minute_hour": 1 / 60,  # 1 minute = 1/60 hour
        "hour_second": 3600,  # 1 hour = 3600 second
        "hour_minute": 60,  # 1 hour = 60 minute
    }

    key = f"{unit_from}_{unit_to}"  # e.g. "meter_kilometer"

    if key in conversions:
        formula = f"for {unit_from} to {unit_to} -> multiply the value by {round(conversions[key], 4)}"
        conversion = conversions[key]
        return round(val * conversion, 4), formula
    else:
        return None, "Conversion not possible"


# stremlit setup
st.set_page_config(page_title="Unit Converter")

st.title("🤖 Unit Converter")

value = st.number_input("Enter the value to convert", min_value=0.1, step=0.1)

unit_from = st.selectbox(
    "Convert From:",
    ["meter", "kilometer", "gram", "kilogram", "second", "minute", "hour"],
)

unit_to = st.selectbox(
    "Convert To:",
    ["meter", "kilometer", "gram", "kilogram", "second", "minute", "hour"],
)

if st.button("Convert"):
    result, formula = convert_units(val=value, unit_from=unit_from, unit_to=unit_to)
    if result is None:
        st.error(formula)
    else:
        st.success(f"result: {result}")
        st.info(f"formula: {formula}")
