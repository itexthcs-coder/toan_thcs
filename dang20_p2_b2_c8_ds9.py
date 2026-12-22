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


def bt_dang20_p2_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        def gametes(g_a, g_b):
            a_list = ['A', 'a'] if g_a == 'Aa' else [g_a[0]]
            b_list = ['B', 'b'] if g_b == 'Bb' else [g_b[0]]
            return [(x, y) for x in a_list for y in b_list]

        def fmt_frac(num, den):
            if num == 0:
                return '0'
            f = Fraction(num, den)
            if f.denominator == 1:
                return str(f.numerator)
            return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

        def pick_wrong_frac(num, den):
            cands = []
            for k in range(1, den):
                if Fraction(k, den) != Fraction(num, den):
                    cands.append(fmt_frac(k, den))
            for d2 in [2, 3, 4, 8, 16]:
                for k in range(1, d2):
                    if Fraction(k, d2) != Fraction(num, den):
                        cands.append(fmt_frac(k, d2))
            return random.choice(list(dict.fromkeys(cands)))

        crosses = [
            (('Aa', 'Bb'), ('Aa', 'Bb')),
            (('Aa', 'Bb'), ('Aa', 'bb')),
            (('Aa', 'Bb'), ('aa', 'Bb')),
            (('AA', 'Bb'), ('Aa', 'Bb')),
            (('Aa', 'BB'), ('Aa', 'Bb')),
            (('Aa', 'bb'), ('aa', 'Bb')),
        ]
        p1, p2 = random.choice(crosses)
        g1 = gametes(p1[0], p1[1])
        g2 = gametes(p2[0], p2[1])
        p1_str = '(%s, %s)' % (p1[0], p1[1])
        p2_str = '(%s, %s)' % (p2[0], p2[1])
        g1_str = '; '.join('(%s, %s)' % g for g in g1)
        g2_str = '; '.join('(%s, %s)' % g for g in g2)

        col_spec = '|c|' + 'c|' * len(g2)
        header = 'Bố $\\backslash$ Mẹ & ' + ' & '.join('$(%s, %s)$' % g for g in g2) + ' \\\\'
        rows = [header, '\\hline']
        offspring = []
        for ga in g1:
            row_cells = ['$(%s, %s)$' % ga]
            for gb in g2:
                offspring.append((ga[0], gb[0], ga[1], gb[1]))
                row_cells.append('$(%s%s, %s%s)$' % (ga[0], gb[0], ga[1], gb[1]))
            rows.append(' & '.join(row_cells) + ' \\\\')
            rows.append('\\hline')

        bang_mau = (
            '\\begin{center}\n'
            '\\begin{tabular}{%s}\n'
            '\\hline\n'
            '%s\n'
            '\\end{tabular}\n'
            '\\end{center}'
            % (col_spec, '\n'.join(rows))
        )

        total = len(offspring)
        n1, n2 = len(g1), len(g2)
        wrong_total = n1 + n2 if n1 + n2 != total else total // 2

        noidungcauhoi = (
            'Ở đậu Hà Lan, allele trội $A$ quy định hạt vàng, allele lặn $a$ quy định hạt xanh; allele trội $B$ quy định hạt trơn, allele lặn $b$ quy định hạt nhăn. Thực hiện phép lai giữa cây bố có kiểu gene $%s$ và cây mẹ có kiểu gene $%s$. Cây con nhận ngẫu nhiên một giao tử từ bố và một giao tử từ mẹ.'
            % (p1_str, p2_str)
        )

        nb_da_1_d = '\\True Cây bố tạo ra $%s$ loại giao tử, cây mẹ tạo ra $%s$ loại giao tử, nên không gian mẫu có $%s$ phần tử' % (n1, n2, total)
        nb_da_1_s = 'Cây bố tạo ra $%s$ loại giao tử, cây mẹ tạo ra $%s$ loại giao tử, nên không gian mẫu có $%s$ phần tử' % (n1, n2, wrong_total)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            'Ta lập bảng tổ hợp giao tử của cây bố và cây mẹ:%sCây bố cho $%s$ loại giao tử $%s$ và cây mẹ cho $%s$ loại giao tử $%s$, suy ra $n(\\Omega) = %s \\cdot %s = %s$.'
            % (bang_mau, n1, g1_str, n2, g2_str, n1, n2, total)
        )

        # TH: vàng và trơn
        vt_list = [o for o in offspring if ('A' in (o[0], o[1])) and ('B' in (o[2], o[3]))]
        n_vt = len(vt_list)
        p_vt = fmt_frac(n_vt, total)
        p_vt_s = pick_wrong_frac(n_vt, total)
        th_da_1_d = '\\True Xác suất để cây con có kiểu hình hạt vàng và trơn là $%s$' % p_vt
        th_da_1_s = 'Xác suất để cây con có kiểu hình hạt vàng và trơn là $%s$' % p_vt_s
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        vt_step = '\\dfrac{%s}{%s}' % (n_vt, total) if p_vt == '\\dfrac{%s}{%s}' % (n_vt, total) else '\\dfrac{%s}{%s} = %s' % (n_vt, total, p_vt)
        loigiai_th_1 = (
            'Cây con có hạt vàng và trơn khi có ít nhất một allele $A$ và ít nhất một allele $B$. Từ bảng tổ hợp có $%s$ kết quả thuận lợi.\\\\\n'
            'Vậy xác suất cần tìm là $%s$.'
            % (n_vt, vt_step)
        )

        # VD: xanh và nhăn
        xn_list = [o for o in offspring if o[0] == 'a' and o[1] == 'a' and o[2] == 'b' and o[3] == 'b']
        n_xn = len(xn_list)
        p_xn = fmt_frac(n_xn, total)
        p_xn_s = pick_wrong_frac(n_xn, total)
        vd_da_1_d = '\\True Xác suất để cây con có kiểu hình hạt xanh và nhăn là $%s$' % p_xn
        vd_da_1_s = 'Xác suất để cây con có kiểu hình hạt xanh và nhăn là $%s$' % p_xn_s
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        if n_xn == 0:
            loigiai_vd_1 = (
                'Từ bảng tổ hợp, không có tổ hợp nào có kiểu gene $(aa, bb)$ nên số kết quả thuận lợi bằng $0$.\\\\\n'
                'Vậy xác suất cần tìm là $0$.'
            )
        else:
            xn_step = '\\dfrac{%s}{%s}' % (n_xn, total) if p_xn == '\\dfrac{%s}{%s}' % (n_xn, total) else '\\dfrac{%s}{%s} = %s' % (n_xn, total, p_xn)
            loigiai_vd_1 = (
                'Cây con có hạt xanh và nhăn khi nhận giao tử $(a, b)$ từ cả bố và mẹ, có $%s$ kết quả thuận lợi.\\\\\n'
                'Vậy xác suất cần tìm là $%s$.'
                % (n_xn, xn_step)
            )

        # VDC: một tính trạng trội và một tính trạng lặn
        vn_list = [o for o in offspring if ('A' in (o[0], o[1])) and o[2] == 'b' and o[3] == 'b']
        xt_list = [o for o in offspring if o[0] == 'a' and o[1] == 'a' and ('B' in (o[2], o[3]))]
        n_one = len(vn_list) + len(xt_list)
        p_one = fmt_frac(n_one, total)
        p_one_s = pick_wrong_frac(n_one, total)
        vdc_da_1_d = '\\True Xác suất để cây con mang một tính trạng trội và một tính trạng lặn là $%s$' % p_one
        vdc_da_1_s = 'Xác suất để cây con mang một tính trạng trội và một tính trạng lặn là $%s$' % p_one_s
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        one_step = '\\dfrac{%s}{%s}' % (n_one, total) if p_one == '\\dfrac{%s}{%s}' % (n_one, total) else '\\dfrac{%s}{%s} = %s' % (n_one, total, p_one)
        loigiai_vdc_1 = (
            'Cây con có hạt vàng, nhăn có $%s$ kết quả; cây con có hạt xanh, trơn có $%s$ kết quả. Tổng cộng có $%s$ kết quả thuận lợi.\\\\\n'
            'Vậy xác suất cần tìm là $%s$.'
            % (len(vn_list), len(xt_list), n_one, one_step)
        )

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

        list_nb_1, list_th_1, list_vd_1, list_vdc_1 = [nb_da_1], [th_da_1], [vd_da_1], [vdc_da_1]
        list_nb_2, list_th_2, list_vd_2, list_vdc_2 = [loigiai_nb_1], [loigiai_th_1], [loigiai_vd_1], [loigiai_vdc_1]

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
