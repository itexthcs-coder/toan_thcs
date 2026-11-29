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


def bt_dang2_p2_b5_c9_hh8(self):
    # Dang 2: Dung hinh dong dang phoi canh cua doan thang (tia doi)
    ab = random.choice([4, 6, 8, 10])
    k_num = random.choice([3, 5])
    k_den = 2
    k_str = "%s,%s" % (k_num // k_den, (k_num % k_den) * 5)
    ap_bp = ab * k_num // k_den
    ap_bp_sai = ab * 2

    tikz_code = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (O) at (0,0);\n"
        "\\coordinate (A) at (-2,1.2);\n"
        "\\coordinate (B) at (-2,-1);\n"
        "\\coordinate (A1) at (3,-1.8);\n"
        "\\coordinate (B1) at (3,1.5);\n"
        "\\coordinate (I) at ($(A)!0.5!(B)$);\n"
        "\\coordinate (I1) at ($(A1)!0.5!(B1)$);\n"
        "\\draw[line width=1pt] (A)--(B) (A1)--(B1);\n"
        "\\draw[line width=1pt, dashed] (A)--(A1) (B)--(B1) (I)--(I1);\n"
        "\\fill (O) circle (1pt) node[above] {$O$};\n"
        "\\fill (A) circle (1pt) node[above left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below left] {$B$};\n"
        "\\fill (A1) circle (1pt) node[below right] {$A'$};\n"
        "\\fill (B1) circle (1pt) node[above right] {$B'$};\n"
        "\\fill (I) circle (1pt) node[left] {$I$};\n"
        "\\fill (I1) circle (1pt) node[right] {$I'$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho điểm $O$ nằm ngoài đoạn thẳng $AB$ có độ dài $%s\\text{ cm}$. Trên các tia đối của tia $OA, OB$ lần lượt lấy các điểm $A', B'$ sao cho $OA' = %s \\cdot OA$ và $OB' = %s \\cdot OB$ (như hình vẽ).\\"
        "%s" % (ab, k_str, k_str, tikz_code)
    )

    nb_da_1_d = "\\True Đoạn thẳng $A'B'$ là hình đồng dạng phối cảnh tâm $O$ của đoạn thẳng $AB$ theo tỉ số $%s$" % k_str
    nb_da_1_s = "Đoạn thẳng $A'B'$ là hình đồng dạng phối cảnh tâm $O$ của đoạn thẳng $AB$ theo tỉ số $\\dfrac{2}{%s}$" % k_num
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Vì $A', B'$ lần lượt nằm trên các tia đối của tia $OA, OB$ thỏa mãn $\\dfrac{OA'}{OA} = \\dfrac{OB'}{OB} = %s$ nên đoạn thẳng $A'B'$ là hình đồng dạng phối cảnh tâm $O$ của đoạn thẳng $AB$ theo tỉ số $k = %s$. Vậy phát biểu đúng." % (k_str, k_str)
    loigiai_nb_1_s = "Tỉ số đồng dạng của $A'B'$ đối với $AB$ là $k = \\dfrac{OA'}{OA} = %s = \\dfrac{%s}{2}$, không phải $\\dfrac{2}{%s}$. Vậy phát biểu sai." % (k_str, k_num, k_num)

    th_da_1_d = "\\True Hai đường thẳng $AB$ và $A'B'$ song song với nhau"
    th_da_1_s = "Hai đường thẳng $AB$ và $A'B'$ cắt nhau tại một điểm khác $O$"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Xét $\\triangle OAB$ và $\\triangle OA'B'$ có $\\dfrac{OA'}{OA} = \\dfrac{OB'}{OB} = %s$ và $\\widehat{AOB} = \\widehat{A'OB'}$ (hai góc đối đỉnh) nên $\\triangle OA'B' \\backsim \\triangle OAB$ (c.g.c). Suy ra $\\widehat{OA'B'} = \\widehat{OAB}$, mà hai góc này ở vị trí so le trong nên $A'B' // AB$. Vậy phát biểu đúng." % k_str
    loigiai_th_1_s = "Từ $\\triangle OA'B' \\backsim \\triangle OAB$ (c.g.c) ta có $\\widehat{OA'B'} = \\widehat{OAB}$ (so le trong), suy ra $AB // A'B'$ nên chúng không thể cắt nhau. Vậy phát biểu sai."

    vd_da_1_d = "\\True Độ dài đoạn thẳng $A'B'$ bằng $%s\\text{ cm}$" % ap_bp
    vd_da_1_s = "Độ dài đoạn thẳng $A'B'$ bằng $%s\\text{ cm}$" % ap_bp_sai
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Vì $\\triangle OA'B' \\backsim \\triangle OAB$ theo tỉ số $%s$ nên $\\dfrac{A'B'}{AB} = %s \\Rightarrow A'B' = %s \\cdot %s = %s\\text{ cm}$. Vậy phát biểu đúng." % (k_str, k_str, k_str, ab, ap_bp)
    loigiai_vd_1_s = "Ta có $A'B' = %s \\cdot AB = %s \\cdot %s = %s\\text{ cm} \\neq %s\\text{ cm}$. Vậy phát biểu sai." % (k_str, k_str, ab, ap_bp, ap_bp_sai)

    vdc_da_1_d = "\\True Gọi $I, I'$ lần lượt là trung điểm của $AB$ và $A'B'$. Ba điểm $I, O, I'$ thẳng hàng và $OI' = %s \\cdot OI$" % k_str
    vdc_da_1_s = "Gọi $I, I'$ lần lượt là trung điểm của $AB$ và $A'B'$. Ba điểm $I, O, I'$ không thẳng hàng"
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Vì $I, I'$ là trung điểm của $AB, A'B'$ nên $I'$ là điểm tương ứng với $I$ qua phép đồng dạng phối cảnh tâm $O$ tỉ số $%s$. Do đó đường thẳng $II'$ đi qua tâm phối cảnh $O$ và $OI' = %s \\cdot OI$. Vậy phát biểu đúng." % (k_str, k_str)
    loigiai_vdc_1_s = "Do $I, I'$ là hai điểm tương ứng trên hai đoạn thẳng đồng dạng phối cảnh tâm $O$ nên ba điểm $I, O, I'$ luôn thẳng hàng. Vậy phát biểu sai."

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
