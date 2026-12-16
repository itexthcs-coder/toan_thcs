# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    if isinstance(val, (Rational, frac)):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang16_p4_b1_c9_hh7(self):
    ang_ACD = random.choice([108, 114, 120, 124])
    ang_CAD = random.choice([24, 28, 32])
    ang_BDC = random.choice([16, 20, 24])
    ang_ADC = 180 - ang_ACD - ang_CAD
    ang_ADB = ang_ADC - ang_BDC
    ang_ABD = ang_ACD + ang_BDC
    bd_len = random.choice([25, 30, 35, 40])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (2.0,0);\n'
        '\\coordinate (C) at (3.6,0);\n'
        '\\coordinate (D) at (5.4,2.2);\n'
        '\\draw[line width=1pt] (A)--(C) (A)--(D) (B)--(D) (C)--(D);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above right] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Ba phòng học $A, B, C$ nằm thẳng hàng dọc theo một hành lang ($B$ nằm giữa $A$ và $C$), còn một trạm phát Wi-Fi đặt tại phòng giáo viên ở vị trí $D$ bên kia sân trường. Biết $\\widehat{ACD} = %s^{\\circ}$, $\\widehat{CAD} = %s^{\\circ}$ và $\\widehat{BDC} = %s^{\\circ}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo các góc $\\widehat{ABD}$ và $\\widehat{ADB}$, giải thích vì sao $\\widehat{ABD}$ là góc tù.\n'
        '\\item Phòng học nào gần trạm phát Wi-Fi $D$ nhất, phòng nào xa nhất? Biết khoảng cách $BD = %s\\text{ m}$ và bán kính phủ sóng ổn định của thiết bị là $%s\\text{ m}$, hỏi phòng $A$ và phòng $C$ có bắt được sóng ổn định hay không?\n'
        '\\end{enumEX}'
        % (ang_ACD, ang_CAD, ang_BDC, tikz, bd_len, bd_len)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xét $\\Delta BCD$, góc $\\widehat{ABD}$ là góc ngoài tại đỉnh $B$, nên:\\\\\n'
        '$\\widehat{ABD} = \\widehat{BCD} + \\widehat{BDC} = %s^{\\circ} + %s^{\\circ} = %s^{\\circ} > 90^{\\circ}$ (vậy $\\widehat{ABD}$ là góc tù).\\\\\n'
        'Trong $\\Delta ACD$, ta có $\\widehat{ADC} = 180^{\\circ} - (%s^{\\circ} + %s^{\\circ}) = %s^{\\circ}$.\\\\\n'
        'Vì $B$ nằm giữa $A$ và $C$ nên tia $DB$ nằm giữa hai tia $DA, DC$, suy ra $\\widehat{ADB} = \\widehat{ADC} - \\widehat{BDC} = %s^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\n'
        '\\item Trong $\\Delta BCD$ có $\\widehat{BCD} = %s^{\\circ}$ là góc tù nên cạnh $BD$ lớn nhất $\\Rightarrow CD < BD$.\\\\\n'
        'Trong $\\Delta ABD$ có $\\widehat{ABD} = %s^{\\circ}$ là góc tù nên cạnh $AD$ lớn nhất $\\Rightarrow BD < AD$.\\\\\n'
        'Từ đó $CD < BD < AD$. Vậy phòng $C$ gần trạm phát $D$ nhất và phòng $A$ xa trạm phát $D$ nhất.\\\\\n'
        'Do $CD < BD = %s\\text{ m}$ nên phòng $C$ nằm trong bán kính phủ sóng $%s\\text{ m}$ và bắt được sóng ổn định; còn $AD > BD = %s\\text{ m}$ nên phòng $A$ nằm ngoài bán kính $%s\\text{ m}$, không bắt được sóng ổn định.\n'
        '\\end{enumEX}'
        % (ang_ACD, ang_BDC, ang_ABD, ang_ACD, ang_CAD, ang_ADC, ang_ADC, ang_BDC, ang_ADB,
           ang_ACD, ang_ABD, bd_len, bd_len, bd_len, bd_len)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
