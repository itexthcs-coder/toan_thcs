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


def bt_dang16_p2_b5_c9_hh8(self):
    # Dang 16: Ung dung thuc te trong thiet ke do hoa va in an
    canh_goc = random.choice([4, 6, 8])
    canh_card = canh_goc // 2
    k_poster = random.choice([10, 12, 15])
    canh_poster = canh_goc * k_poster
    k_poster_card = k_poster * 2
    k_s = k_poster**2

    tabular_code = (
        "\\begin{center}\n"
        "\\begin{tabular}{|c|c|c|}\n"
        "\\hline\n"
        "Sản phẩm in ấn & Tỉ số so với bản gốc & Độ dài cạnh logo \\\\ \n"
        "\\hline\n"
        "Bản gốc máy tính & $1$ & $%s\\text{ cm}$ \\\\ \n"
        "\\hline\n"
        "Danh thiếp & $0,5$ & $a\\text{ (cm)}$ \\\\ \n"
        "\\hline\n"
        "Áp phích quảng cáo & $%s$ & $b\\text{ (cm)}$ \\\\ \n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}" % (canh_goc, k_poster)
    )

    noidungcauhoi = (
        "Một nhà thiết kế đồ họa tạo một mẫu logo hình tam giác đều có cạnh $%s\\text{ cm}$ trên máy tính. Khi in lên danh thiếp, logo được thu nhỏ với tỉ số $0,5$; còn khi in lên áp phích quảng cáo, logo được phóng to với tỉ số $%s$ so với bản gốc trên máy tính (như bảng thông số).\\"
        "%s" % (canh_goc, k_poster, tabular_code)
    )

    nb_da_1_d = "\\True Logo trên danh thiếp và logo trên áp phích đều đồng dạng với bản gốc trên máy tính"
    nb_da_1_s = "Chỉ có logo trên áp phích đồng dạng với bản gốc, còn logo trên danh thiếp không đồng dạng"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Các logo sau khi phóng to hoặc thu nhỏ đều giữ nguyên hình dạng tam giác đều nên đều đồng dạng với bản gốc trên máy tính. Vậy phát biểu đúng."
    loigiai_nb_1_s = "Cả hình phóng to và hình thu nhỏ của một hình đều đồng dạng với hình ban đầu. Vậy phát biểu sai."

    th_da_1_d = "\\True Cạnh của logo in trên danh thiếp dài $a = %s\\text{ cm}$" % canh_card
    th_da_1_s = "Cạnh của logo in trên danh thiếp dài $a = %s\\text{ cm}$" % (canh_goc * 2)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Vì logo trên danh thiếp thu nhỏ với tỉ số $0,5$ so với bản gốc nên $a = 0,5 \\cdot %s = %s\\text{ cm}$. Vậy phát biểu đúng." % (canh_goc, canh_card)
    loigiai_th_1_s = "Logo trên danh thiếp thu nhỏ với tỉ số $0,5$ nên cạnh bằng $0,5 \\cdot %s = %s\\text{ cm}$, không phải gấp đôi. Vậy phát biểu sai." % (canh_goc, canh_card)

    vd_da_1_d = "\\True Logo trên áp phích là hình phóng to của logo trên danh thiếp với tỉ số $%s$" % k_poster_card
    vd_da_1_s = "Logo trên áp phích là hình phóng to của logo trên danh thiếp với tỉ số $%s$" % (k_poster // 2)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Cạnh của logo trên áp phích là $b = %s \\cdot %s = %s\\text{ cm}$. Tỉ số phóng to của áp phích so với danh thiếp là $\\dfrac{b}{a} = \\dfrac{%s}{%s} = %s$. Vậy phát biểu đúng." % (k_poster, canh_goc, canh_poster, canh_poster, canh_card, k_poster_card)
    loigiai_vd_1_s = "Tỉ số kích thước giữa logo trên áp phích và logo trên danh thiếp là $\\dfrac{%s}{0,5} = %s$, không phải $\\dfrac{%s}{2}$. Vậy phát biểu sai." % (k_poster, k_poster_card, k_poster)

    vdc_da_1_d = "\\True Diện tích của logo trên áp phích gấp $%s$ lần diện tích bản gốc trên máy tính" % k_s
    vdc_da_1_s = "Diện tích của logo trên áp phích gấp $%s$ lần diện tích bản gốc trên máy tính" % k_poster
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Tỉ số diện tích của hai hình đồng dạng bằng bình phương tỉ số đồng dạng, nên diện tích logo trên áp phích gấp $%s^2 = %s$ lần diện tích bản gốc. Vậy phát biểu đúng." % (k_poster, k_s)
    loigiai_vdc_1_s = "Diện tích tăng theo bình phương tỉ số đồng dạng, tức là gấp $%s^2 = %s$ lần, không phải $%s$ lần. Vậy phát biểu sai." % (k_poster, k_s, k_poster)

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
