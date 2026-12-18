# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP


def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def bt_dang14_p4_b5_c9_hh7(self):
    k = random.randint(1, 3)
    # 2*m = 12k, h = 8k, AB = AE = 10k (c=5k -> AE=10k) -> chọn k=1,2,3 (tỉ lệ 3-4-5 nhân 2k -> nửa đáy 6k, cao 8k, cạnh bên 10k -> 8k chia 3? Chú ý AM = 8k không chia hết cho 3! Chọn nhân 3: nửa đáy m = 9t, cao h = 12t, cạnh bên AE = 15t!)
    # Check: m = 9*k => BE = 18*k; h = AM = 12*k (chia hết cho 3!! AD = 8*k, DM = 4*k!); AE = AB = 15*k => AC = 7,5*k? Nếu k chẵn k=2t:
    t = random.randint(1, 2)
    ac = 15 * t
    ae = 30 * t
    be = 36 * t
    am = 24 * t
    ad = 16 * t
    dm = 8 * t
    s_abe = (am * be) // 2
    s_abc = s_abe // 2

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ có đường phân giác $AD$ ($D \\in BC$) sao cho $BD = 2DC$. Trên đường thẳng $AC$, lấy điểm $E$ sao cho $C$ là trung điểm của $AE$. Kéo dài $AD$ cắt $BE$ tại $M$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $D$ là trọng tâm của $\\Delta ABE$, từ đó suy ra $\\Delta ABE$ cân tại $A$ và $AM$ là đường cao ứng với cạnh $BE$.
\\item Biết $AC = %s\\text{ cm}$, $BE = %s\\text{ cm}$ và $AM = %s\\text{ cm}$. Hãy tính độ dài $AE, AD, DM$ và diện tích $\\Delta ABC$.
\\end{enumEX}'''
        % (str(ac), str(be), str(am))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Trong $\\Delta ABE$, vì $C$ là trung điểm của cạnh $AE$ nên $BC$ là đường trung tuyến xuất phát từ $B$.\\\\
Vì $D$ nằm trên đoạn $BC$ và $BD = 2DC$ nên $BD = \\dfrac{2}{3}BC$, suy ra $D$ là trọng tâm của $\\Delta ABE$.\\\\
Do đó đường thẳng $AD$ (tức $AM$) là đường trung tuyến xuất phát từ $A$ của $\\Delta ABE$.\\\\
Vì $AM$ vừa là đường trung tuyến vừa là đường phân giác xuất phát từ $A$ nên $\\Delta ABE$ cân tại $A$, suy ra $AM \\perp BE$, tức $AM$ là đường cao của $\\Delta ABE$.
\\item Vì $C$ là trung điểm của $AE$ nên $AE = 2AC = 2 \\cdot %s = %s\\text{ cm}$.\\\\
Do $D$ là trọng tâm của $\\Delta ABE$ nằm trên trung tuyến $AM$ nên $AD = \\dfrac{2}{3}AM = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$ và $DM = \\dfrac{1}{3}AM = %s\\text{ cm}$.\\\\
Diện tích $\\Delta ABE$ là $S_{\\Delta ABE} = \\dfrac{1}{2} AM \\cdot BE = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$.\\\\
Vì $BC$ là đường trung tuyến của $\\Delta ABE$ ($C$ là trung điểm $AE$) nên $S_{\\Delta ABC} = \\dfrac{1}{2} S_{\\Delta ABE} = \\dfrac{%s}{2} = %s\\text{ cm}^2$.
\\end{enumEX}'''
        % (str(ac), str(ae), str(am), str(ad), str(dm), str(am), str(be), str(s_abe), str(s_abe), str(s_abc))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
