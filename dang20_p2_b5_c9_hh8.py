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


def bt_dang20_p2_b5_c9_hh8(self):
    # Dang 20: Ung dung thuc te quang hoc may anh hop (buong toi)
    f_cm = random.choice([12, 15, 18])
    k = 20
    d_cm = f_cm * k
    d_m_str = "%s,%s" % (d_cm // 100, str(d_cm % 100).rstrip("0")) if d_cm % 100 != 0 else str(d_cm // 100)
    h_anh = 12
    h_vat_cm = h_anh * k
    h_vat_str = "%s,%s" % (h_vat_cm // 100, str(h_vat_cm % 100).rstrip("0")) if h_vat_cm % 100 != 0 else str(h_vat_cm // 100)
    h_anh_moi = 15
    d_moi_cm = 4 * d_cm // 5
    delta_d_cm = d_cm - d_moi_cm
    delta_d_str = "%s,%s" % (delta_d_cm // 100, str(delta_d_cm % 100).rstrip("0")) if delta_d_cm % 100 != 0 else str(delta_d_cm // 100)

    tikz_code = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (O) at (0,0);\n"
        "\\coordinate (A) at (-3.5,1.8);\n"
        "\\coordinate (B) at (-3.5,-1.8);\n"
        "\\coordinate (A1) at (1.4,-0.72);\n"
        "\\coordinate (B1) at (1.4,0.72);\n"
        "\\draw[line width=1pt] (A)--(B) (A1)--(B1);\n"
        "\\draw[line width=1pt, dashed] (A)--(A1) (B)--(B1) (-3.5,0)--(1.4,0);\n"
        "\\fill (O) circle (1pt) node[above] {$O$};\n"
        "\\fill (A) circle (1pt) node[above left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below left] {$B$};\n"
        "\\fill (A1) circle (1pt) node[below right] {$A'$};\n"
        "\\fill (B1) circle (1pt) node[above right] {$B'$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Một chiếc máy ảnh hộp đơn giản (buồng tối) có khoảng cách từ lỗ kim $O$ đến màn hứng ảnh là $%s\\text{ cm}$. Người ta dùng máy ảnh này để chụp một bức tượng $AB$ cao $%s\\text{ m}$ đặt thẳng đứng cách lỗ kim $%s\\text{ m}$ (ảnh $A'B'$ thu được trên màn hứng ảnh lộn ngược và song song với bức tượng như hình vẽ).\\"
        "%s" % (f_cm, h_vat_str, d_m_str, tikz_code)
    )

    nb_da_1_d = "\\True Lỗ kim $O$ đóng vai trò là tâm phối cảnh của bức tượng $AB$ và ảnh $A'B'$ thu được trên màn"
    nb_da_1_s = "Ảnh $A'B'$ trên màn hứng ảnh là hình phóng to của bức tượng $AB$"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Các tia sáng nối các điểm tương ứng trên bức tượng $AB$ và ảnh $A'B'$ đều đi qua lỗ kim $O$, do đó $O$ là tâm phối cảnh của $AB$ và $A'B'$. Vậy phát biểu đúng."
    loigiai_nb_1_s = "Vì khoảng cách từ lỗ kim đến màn hứng ảnh nhỏ hơn rất nhiều so với khoảng cách từ vật đến lỗ kim nên ảnh $A'B'$ là hình thu nhỏ của bức tượng $AB$. Vậy phát biểu sai."

    th_da_1_d = "\\True Tỉ số đồng dạng của $\\triangle OA'B'$ và $\\triangle OAB$ bằng $\\dfrac{1}{20}$"
    th_da_1_s = "Tỉ số đồng dạng của $\\triangle OA'B'$ và $\\triangle OAB$ bằng $\\dfrac{1}{10}$"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Đổi $%s\\text{ m} = %s\\text{ cm}$. Vì $A'B' // AB$ nên $\\triangle OA'B' \\backsim \\triangle OAB$ theo tỉ số đường cao tương ứng bằng $\\dfrac{%s}{%s} = \\dfrac{1}{20}$. Vậy phát biểu đúng." % (d_m_str, d_cm, f_cm, d_cm)
    loigiai_th_1_s = "Đổi $%s\\text{ m} = %s\\text{ cm}$, tỉ số đồng dạng của $\\triangle OA'B'$ và $\\triangle OAB$ là $\\dfrac{%s}{%s} = \\dfrac{1}{20}$, không phải $\\dfrac{1}{10}$. Vậy phát biểu sai." % (d_m_str, d_cm, f_cm, d_cm)

    vd_da_1_d = "\\True Chiều cao của ảnh bức tượng hiện trên màn hứng ảnh là $%s\\text{ cm}$" % h_anh
    vd_da_1_s = "Chiều cao của ảnh bức tượng hiện trên màn hứng ảnh là $%s\\text{ cm}$" % (h_anh * 2)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Đổi $%s\\text{ m} = %s\\text{ cm}$. Chiều cao ảnh trên màn là $A'B' = \\dfrac{1}{20} \\cdot AB = \\dfrac{%s}{20} = %s\\text{ cm}$. Vậy phát biểu đúng." % (h_vat_str, h_vat_cm, h_vat_cm, h_anh)
    loigiai_vd_1_s = "Chiều cao ảnh trên màn là $A'B' = \\dfrac{%s}{20} = %s\\text{ cm} \\neq %s\\text{ cm}$. Vậy phát biểu sai." % (h_vat_cm, h_anh, h_anh * 2)

    vdc_da_1_d = "\\True Nếu muốn ảnh thu được cao $%s\\text{ cm}$ (giữ nguyên cấu tạo máy ảnh) thì phải di chuyển máy ảnh lại gần bức tượng thêm $%s\\text{ m}$" % (h_anh_moi, delta_d_str)
    vdc_da_1_s = "Nếu muốn ảnh thu được cao $%s\\text{ cm}$ (giữ nguyên cấu tạo máy ảnh) thì phải di chuyển máy ảnh ra xa bức tượng thêm $%s\\text{ m}$" % (h_anh_moi, delta_d_str)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Để ảnh cao $A'B' = %s\\text{ cm}$, gọi $d'$ là khoảng cách mới từ bức tượng đến lỗ kim. Ta có $\\dfrac{%s}{d'} = \\dfrac{%s}{%s} \\Rightarrow d' = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ cm}$. Vậy cần di chuyển máy ảnh lại gần bức tượng một đoạn là $%s - %s = %s\\text{ cm} = %s\\text{ m}$. Vậy phát biểu đúng." % (h_anh_moi, f_cm, h_anh_moi, h_vat_cm, f_cm, h_vat_cm, h_anh_moi, d_moi_cm, d_cm, d_moi_cm, delta_d_cm, delta_d_str)
    loigiai_vdc_1_s = "Muốn ảnh lớn hơn thì phải đưa máy ảnh lại gần vật hơn (giảm khoảng cách từ $%s\\text{ cm}$ xuống $%s\\text{ cm}$), không phải di chuyển ra xa. Vậy phát biểu sai." % (d_cm, d_moi_cm)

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
