import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import re
from math import degrees
from sympy import simplify, collect
from itertools import combinations
import itertools
import time
from datetime import datetime, timedelta


def bt_dang11_p2_b5_c9_hh8(self):
    # Dang 11: Tia phan giac goc nhon trong tam giac vuong ket hop tam giac dong dang
    m = random.choice([1, 2, 3])
    ab, ac, bc = 6 * m, 8 * m, 10 * m
    ad = 3 * m
    dc = 5 * m
    ch = 4 * m
    s_bdc = bc * ad // 2

    tikz_code = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (B) at (0,3);\n"
        "\\coordinate (C) at (4,0);\n"
        "\\coordinate (D) at (1.5,0);\n"
        "\\coordinate (H) at (2.4,1.2);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D) (D)--(H);\n"
        "\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n"
        "\\fill (A) circle (1pt) node[below left] {$A$};\n"
        "\\fill (B) circle (1pt) node[above left] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (D) circle (1pt) node[below] {$D$};\n"
        "\\fill (H) circle (1pt) node[above right] {$H$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho $\\triangle ABC$ vuông tại $A$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$. Tia phân giác của góc $B$ cắt cạnh $AC$ tại $D$. Kẻ $DH \\perp BC$ tại $H$ (như hình vẽ).\\"
        "%s" % (ab, ac, tikz_code)
    )

    nb_da_1_d = "\\True $\\triangle CHD \\backsim \\triangle CAB$ theo trường hợp góc -- góc (g.g)"
    nb_da_1_s = "$\\triangle CHD \\backsim \\triangle CBA$ theo trường hợp góc -- góc (g.g)"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Hai tam giác vuông $CHD$ (vuông tại $H$) và $CAB$ (vuông tại $A$) có góc nhọn $\\widehat{C}$ chung nên $\\triangle CHD \\backsim \\triangle CAB$ (g.g). Vậy phát biểu đúng."
    loigiai_nb_1_s = "Hai tam giác vuông $CHD$ và $CAB$ có $\\widehat{H} = \\widehat{A} = 90^\\circ$ và $\\widehat{C}$ chung nên $\\triangle CHD \\backsim \\triangle CAB$, không phải $\\triangle CBA$. Vậy phát biểu sai."

    th_da_1_d = "\\True Độ dài đoạn thẳng $AD$ bằng $%s\\text{ cm}$" % ad
    th_da_1_s = "Độ dài đoạn thẳng $AD$ bằng $%s\\text{ cm}$" % ch
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = (
        "Theo định lí Pythagore, $BC = \\sqrt{AB^2 + AC^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ cm}$.\\"
        "Vì $BD$ là phân giác của $\\widehat{ABC}$ nên $\\dfrac{AD}{DC} = \\dfrac{AB}{BC} = \\dfrac{%s}{%s} = \\dfrac{3}{5} \\Rightarrow \\dfrac{AD}{AC} = \\dfrac{3}{8} \\Rightarrow AD = \\dfrac{3}{8} \\cdot %s = %s\\text{ cm}$. Vậy phát biểu đúng." % (ab, ac, bc, ab, bc, ac, ad)
    )
    loigiai_th_1_s = "Áp dụng tính chất đường phân giác ta tính được $BC = %s\\text{ cm}$ và $AD = \\dfrac{3}{8}AC = %s\\text{ cm} \\neq %s\\text{ cm}$. Vậy phát biểu sai." % (bc, ad, ch)

    vd_da_1_d = "\\True Độ dài đoạn thẳng $CH$ bằng $%s\\text{ cm}$" % ch
    vd_da_1_s = "Độ dài đoạn thẳng $CH$ bằng $%s\\text{ cm}$" % dc
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Ta có $DC = AC - AD = %s - %s = %s\\text{ cm}$. Từ $\\triangle CHD \\backsim \\triangle CAB$ suy ra $\\dfrac{CH}{CA} = \\dfrac{CD}{CB} \\Rightarrow CH = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ cm}$. Vậy phát biểu đúng." % (ac, ad, dc, dc, ac, bc, ch)
    loigiai_vd_1_s = "Từ $\\triangle CHD \\backsim \\triangle CAB$ ta tính được $CH = \\dfrac{CD \\cdot CA}{CB} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ cm} \\neq %s\\text{ cm}$. Vậy phát biểu sai." % (dc, ac, bc, ch, dc)

    vdc_da_1_d = "\\True Diện tích $\\triangle BDC$ bằng $%s\\text{ cm}^2$" % s_bdc
    vdc_da_1_s = "Diện tích $\\triangle BDC$ bằng $%s\\text{ cm}^2$" % (s_bdc * 2)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Vì $D$ nằm trên tia phân giác góc $B$ nên $DH = DA = %s\\text{ cm}$. Diện tích $\\triangle BDC$ bằng $\\dfrac{1}{2} \\cdot DH \\cdot BC = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$. Vậy phát biểu đúng." % (ad, ad, bc, s_bdc)
    loigiai_vdc_1_s = "Ta có $DH = DA = %s\\text{ cm}$ nên $S_{BDC} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2 \\neq %s\\text{ cm}^2$. Vậy phát biểu sai." % (ad, ad, bc, s_bdc, s_bdc * 2)

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    loigiai_nb_1 = loigiai_nb_1_d if '\\True' in nb_da_1 else loigiai_nb_1_s
    loigiai_th_1 = loigiai_th_1_d if '\\True' in th_da_1 else loigiai_th_1_s
    loigiai_vd_1 = loigiai_vd_1_d if '\\True' in vd_da_1 else loigiai_vd_1_s
    loigiai_vdc_1 = loigiai_vdc_1_d if '\\True' in vdc_da_1 else loigiai_vdc_1_s

    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

    combined_nb = list(zip(list_nb_1, [loigiai_nb_1]))
    combined_th = list(zip(list_th_1, [loigiai_th_1]))
    combined_vd = list(zip(list_vd_1, [loigiai_vd_1]))
    combined_vdc = list(zip(list_vdc_1, [loigiai_vdc_1]))

    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
