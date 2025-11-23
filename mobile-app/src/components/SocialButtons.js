import React from "react";
import { View, TouchableOpacity, Text, StyleSheet } from "react-native";
import { Ionicons } from "@expo/vector-icons";
import { COLORS } from "../constants/colors";

const SocialButtons = () => {
  return (
    <>
      <View style={styles.divider}>
        <View style={styles.dividerLine} />
        <Text style={styles.dividerText}>hoặc</Text>
        <View style={styles.dividerLine} />
      </View>
      <View style={styles.container}>
        <TouchableOpacity style={styles.button}>
          <Ionicons name="logo-google" size={24} color={COLORS.google} />
        </TouchableOpacity>
        <TouchableOpacity style={styles.button}>
          <Ionicons name="logo-facebook" size={24} color={COLORS.facebook} />
        </TouchableOpacity>
        <TouchableOpacity style={styles.button}>
          <Ionicons name="logo-apple" size={24} color={COLORS.black} />
        </TouchableOpacity>
      </View>
    </>
  );
};

const styles = StyleSheet.create({
  divider: { flexDirection: "row", alignItems: "center", marginVertical: 20 },
  dividerLine: { flex: 1, height: 1, backgroundColor: COLORS.divider },
  dividerText: {
    marginHorizontal: 15,
    color: COLORS.placeholder,
    fontSize: 14,
  },
  container: { flexDirection: "row", justifyContent: "center", gap: 20 },
  button: {
    width: 50,
    height: 50,
    borderRadius: 25,
    backgroundColor: COLORS.inputBg,
    justifyContent: "center",
    alignItems: "center",
    borderWidth: 1,
    borderColor: COLORS.border,
  },
});

export default SocialButtons;
