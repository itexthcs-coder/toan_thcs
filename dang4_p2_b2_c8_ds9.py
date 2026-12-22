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


def bt_dang4_p2_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        def is_prime_int(n):
            if n < 2:
                return False
            for i in range(2, int(n ** 0.5) + 1):
                if n % i == 0:
                    return False
            return True

        def fmt_frac(num, den):
            f = Fraction(num, den)
            if f.denominator == 1:
                return str(f.numerator)
            return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

        def pick_wrong_frac(num, den):
            cands = []
            for k in range(1, den):
                if Fraction(k, den) != Fraction(num, den):
                    cands.append(fmt_frac(k, den))
            return random.choice(cands)

        while True:
            a, b, c = sorted(random.sample(range(1, 10), 3))
            digits = [a, b, c]
            omega = [10 * x + y for x in digits for y in digits]
            div_opts = [(d, [v for v in omega if v % d == 0]) for d in [2, 3, 4, 5, 6, 9]]
            div_valid = [(d, lst) for d, lst in div_opts if 0 < len(lst) < 9]
            primes = [v for v in omega if is_prime_int(v)]
            odds = [v for v in omega if v % 2 == 1]
            if div_valid and 0 < len(primes) < 9 and 0 < len(odds) < 9:
                break

        d_div, fav_div = random.choice(div_valid)
        omega_str = '; '.join(str(v) for v in omega)
        noidungcauhoi = (
            'Cho hai túi I và II, mỗi túi chứa $3$ tấm thẻ được ghi các số $%s; %s; %s$. Rút ngẫu nhiên từ mỗi túi ra một tấm thẻ và ghép thành số có hai chữ số với chữ số trên tấm thẻ rút từ túi I là chữ số hàng chục.'
            % (a, b, c)
        )

        nb_da_1_d = '\\True Không gian mẫu của phép thử gồm $9$ số tự nhiên có hai chữ số'
        nb_da_1_s = 'Không gian mẫu của phép thử gồm $6$ số tự nhiên có hai chữ số'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Không gian mẫu là $\\Omega = \\{%s\\}$, gồm $9$ phần tử đồng khả năng.' % omega_str

        # TH: chia hết cho d_div
        n_div = len(fav_div)
        wrong_div = n_div + 1 if n_div < 8 else n_div - 1
        fav_div_str = '; '.join(str(v) for v in fav_div)
        non_div = [v for v in omega if v % d_div != 0]
        wrong_sample = sorted(fav_div + [non_div[0]]) if n_div < 8 else fav_div[:-1]
        wrong_sample_str = '; '.join(str(v) for v in wrong_sample)
        th_da_1_d = '\\True Có $%s$ kết quả thuận lợi cho biến cố $A$: ``Số tạo thành chia hết cho $%s$\'\' là $%s$' % (n_div, d_div, fav_div_str)
        th_da_1_s = 'Có $%s$ kết quả thuận lợi cho biến cố $A$: ``Số tạo thành chia hết cho $%s$\'\' là $%s$' % (len(wrong_sample), d_div, wrong_sample_str)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Trong tập $\\Omega$, các số chia hết cho $%s$ là $%s$, suy ra có $%s$ kết quả thuận lợi.' % (d_div, fav_div_str, n_div)

        # VD: số nguyên tố
        n_pr = len(primes)
        p_pr = fmt_frac(n_pr, 9)
        p_pr_s = pick_wrong_frac(n_pr, 9)
        pr_str = '; '.join(str(v) for v in primes)
        pr_step = '\\dfrac{%s}{9}' % n_pr if p_pr == '\\dfrac{%s}{9}' % n_pr else '\\dfrac{%s}{9} = %s' % (n_pr, p_pr)
        vd_da_1_d = '\\True Xác suất của biến cố $B$: ``Số tạo thành là số nguyên tố\'\' bằng $%s$' % p_pr
        vd_da_1_s = 'Xác suất của biến cố $B$: ``Số tạo thành là số nguyên tố\'\' bằng $%s$' % p_pr_s
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            'Các số nguyên tố trong không gian mẫu $\\Omega$ là $%s$, suy ra $n(B) = %s$.\\\\\n'
            'Vậy xác suất của biến cố $B$ là $P(B) = %s$.'
            % (pr_str, n_pr, pr_step)
        )

        # VDC: số lẻ hoặc số chẵn
        parity_mode = random.choice(['lẻ', 'chẵn'])
        if parity_mode == 'lẻ':
            fav_par = odds
            end_digits = [d for d in digits if d % 2 == 1]
        else:
            fav_par = [v for v in omega if v % 2 == 0]
            end_digits = [d for d in digits if d % 2 == 0]
        n_par = len(fav_par)
        p_par = fmt_frac(n_par, 9)
        p_par_s = pick_wrong_frac(n_par, 9)
        par_str = '; '.join(str(v) for v in fav_par)
        end_str = ' hoặc '.join('$%s$' % d for d in end_digits)
        par_step = '\\dfrac{%s}{9}' % n_par if p_par == '\\dfrac{%s}{9}' % n_par else '\\dfrac{%s}{9} = %s' % (n_par, p_par)
        vdc_da_1_d = '\\True Xác suất của biến cố $C$: ``Số tạo thành là số %s\'\' bằng $%s$' % (parity_mode, p_par)
        vdc_da_1_s = 'Xác suất của biến cố $C$: ``Số tạo thành là số %s\'\' bằng $%s$' % (parity_mode, p_par_s)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            'Các kết quả thuận lợi cho biến cố $C$ (tận cùng là %s) gồm $%s$ số: $%s$.\\\\\n'
            'Vậy xác suất của biến cố $C$ là $P(C) = %s$.'
            % (end_str, n_par, par_str, par_step)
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
