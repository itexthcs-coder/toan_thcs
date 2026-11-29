import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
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
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def bt_dang1_p2_b2_c9_hh8(self):
    # Dạng 1: Trường hợp đồng dạng cạnh - cạnh - cạnh và tính chất chu vi
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            b1, b2, b3 = sorted(random.sample([2, 3, 4, 5, 6, 7], 3))
            if b1 + b2 > b3 and math.gcd(math.gcd(b1, b2), b3) == 1:
                break
        k_num = random.choice([2, 3, 4])
        k_den = random.choice([1, 2, 3])
        while k_num == k_den or math.gcd(k_num, k_den) != 1:
            k_den = random.choice([1, 2, 3, 4])
        ab = b1 * k_num
        ac = b2 * k_num
        bc = b3 * k_num

        de = b1 * k_den
        ef = b3 * k_den
        df = b2 * k_den
        chu_vi_def = de + ef + df
        df_sai = df + random.choice([1, 2])

        frac_k = Fraction(k_num, k_den)
        frac_k_inv = Fraction(k_den, k_num)
        str_k = str(frac_k.numerator) if frac_k.denominator == 1 else '\\dfrac{%s}{%s}' % (frac_k.numerator, frac_k.denominator)
        str_k_inv = str(frac_k_inv.numerator) if frac_k_inv.denominator == 1 else '\\dfrac{%s}{%s}' % (frac_k_inv.numerator, frac_k_inv.denominator)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0.8,2.2);\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (3.2,0);\n'
            '\\coordinate (D) at (5.2,1.6);\n'
            '\\coordinate (F) at (4.6,0);\n'
            '\\coordinate (E) at (7.0,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (D)--(F)--(E)--cycle;\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above] {$D$};\n'
            '\\fill (F) circle (1pt) node[left] {$F$};\n'
            '\\fill (E) circle (1pt) node[right] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_so_lieu = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|}\n'
            '\\hline\n'
            'Tam giác & Cạnh ngắn nhất & Cạnh trung bình & Cạnh dài nhất \\\\ \n'
            '\\hline\n'
            '$\\triangle ABC$ & $AB = %s\\text{ cm}$ & $AC = %s\\text{ cm}$ & $BC = %s\\text{ cm}$ \\\\ \n'
            '\\hline\n'
            '$\\triangle DEF$ & $DE = %s\\text{ cm}$ & $DF$ & $EF = %s\\text{ cm}$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (ab, ac, bc, de, ef)

        noidungcauhoi = (
            '''Cho tam giác $ABC$ có độ dài các cạnh $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$, $BC = %s\\text{ cm}$ và tam giác $DEF$ có chu vi bằng $%s\\text{ cm}$, biết $DE = %s\\text{ cm}$, $EF = %s\\text{ cm}$.\\
%s
%s''' % (ab, ac, bc, chu_vi_def, de, ef, bang_so_lieu, hinh_ve)
        )

        # Mệnh đề a (Nhận biết)
        nb_da_1_d = '\\True Độ dài cạnh $DF$ của tam giác $DEF$ bằng $%s\\text{ cm}$' % df
        nb_da_1_s = 'Độ dài cạnh $DF$ của tam giác $DEF$ bằng $%s\\text{ cm}$' % df_sai
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        nb_da_1 = random.choice(list_nb_da_1)
        list_nb_1 = [nb_da_1]
        loigiai_nb_1 = (
            '''Chu vi tam giác $DEF$ bằng $%s\\text{ cm}$ nên $DE + EF + DF = %s$.\\
Suy ra $DF = %s - (%s + %s) = %s\\text{ (cm)}$.'''
            % (chu_vi_def, chu_vi_def, chu_vi_def, de, ef, df)
        )
        list_nb_2 = [loigiai_nb_1]

        # Mệnh đề b (Thông hiểu)
        th_da_1_d = '\\True Hai tam giác $ABC$ và $DEF$ đồng dạng với nhau theo tỉ số đồng dạng $k = %s$' % str_k
        th_da_1_s = 'Hai tam giác $ABC$ và $DEF$ đồng dạng với nhau theo tỉ số đồng dạng $k = %s$' % str_k_inv
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        th_da_1 = random.choice(list_th_da_1)
        list_th_1 = [th_da_1]
        loigiai_th_1 = (
            '''Sắp xếp độ dài các cạnh của hai tam giác theo thứ tự tăng dần:\\
Tam giác $ABC$ có $AB = %s < AC = %s < BC = %s$.\\
Tam giác $DEF$ có $DE = %s < DF = %s < EF = %s$.\\
Ta có $\\dfrac{AB}{DE} = \\dfrac{%s}{%s} = %s$; $\\dfrac{AC}{DF} = \\dfrac{%s}{%s} = %s$; $\\dfrac{BC}{EF} = \\dfrac{%s}{%s} = %s$.\\
Suy ra $\\dfrac{AB}{DE} = \\dfrac{AC}{DF} = \\dfrac{BC}{EF} = %s$, nên $\\triangle ABC \\backsim \\triangle DEF$ theo tỉ số đồng dạng $k = %s$.'''
            % (ab, ac, bc, de, df, ef, ab, de, str_k, ac, df, str_k, bc, ef, str_k, str_k, str_k)
        )
        list_th_2 = [loigiai_th_1]

        # Mệnh đề c (Vận dụng)
        vd_da_1_d = '\\True Kí hiệu đồng dạng viết đúng thứ tự đỉnh tương ứng là $\\triangle ABC \\backsim \\triangle DEF$'
        vd_da_1_s = 'Kí hiệu đồng dạng viết đúng thứ tự đỉnh tương ứng là $\\triangle ABC \\backsim \\triangle DFE$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        vd_da_1 = random.choice(list_vd_da_1)
        list_vd_1 = [vd_da_1]
        loigiai_vd_1 = (
            '''Vì $\\dfrac{AB}{DE} = \\dfrac{AC}{DF} = \\dfrac{BC}{EF}$ nên đỉnh $A$ tương ứng với đỉnh $D$, đỉnh $B$ tương ứng với đỉnh $E$ và đỉnh $C$ tương ứng với đỉnh $F$.\\
Vậy kí hiệu đồng dạng viết đúng là $\\triangle ABC \\backsim \\triangle DEF$.'''
        )
        list_vd_2 = [loigiai_vd_1]

        # Mệnh đề d (Vận dụng cao)
        vdc_da_1_d = '\\True Tỉ số hai đường trung tuyến xuất phát từ đỉnh $A$ của $\\triangle ABC$ và đỉnh $D$ của $\\triangle DEF$ bằng $%s$' % str_k
        vdc_da_1_s = 'Tỉ số hai đường trung tuyến xuất phát từ đỉnh $A$ của $\\triangle ABC$ và đỉnh $D$ của $\\triangle DEF$ bằng $%s$' % str_k_inv
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        vdc_da_1 = random.choice(list_vdc_da_1)
        list_vdc_1 = [vdc_da_1]
        loigiai_vdc_1 = (
            '''Vì $\\triangle ABC \\backsim \\triangle DEF$ theo tỉ số đồng dạng $k = %s$ nên tỉ số hai đường trung tuyến tương ứng xuất phát từ đỉnh $A$ và đỉnh $D$ bằng tỉ số đồng dạng $k = %s$.'''
            % (str_k, str_k)
        )
        list_vdc_2 = [loigiai_vdc_1]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    # Lặp đến khi đáp án có từ 1 đến 3 đúng
    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)

        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)
        
        if 1 <= true_count <= 3:
            break

    # Gán lại vào list
    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

    combined_nb = list(zip(list_nb_1, list_nb_2))
    combined_th = list(zip(list_th_1, list_th_2))
    combined_vd = list(zip(list_vd_1, list_vd_2))
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))

    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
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
