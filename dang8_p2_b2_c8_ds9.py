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


def bt_dang8_p2_b2_c8_ds9(self):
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

        def is_square_int(n):
            r = int(n ** 0.5)
            return r * r == n

        def fmt_frac(num, den):
            f = Fraction(num, den)
            if f.denominator == 1:
                return str(f.numerator)
            return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

        def pick_wrong_frac(num, den):
            cands = []
            for d2 in [2, 3, 4, 5, 8, 9, 12, 16, 20, 25]:
                for k in range(1, d2):
                    if Fraction(k, d2) != Fraction(num, den):
                        cands.append(fmt_frac(k, d2))
            return random.choice(list(dict.fromkeys(cands)))

        m, k = random.choice([(3, 3), (3, 4), (4, 3), (4, 4), (4, 5)])
        A = list(range(1, m + 1))
        B = list(range(1, k + 1))
        pairs = [(x_v, y_v) for x_v in A for y_v in B]
        total = m * k
        wrong_total = m + k

        a_str = '; '.join(str(v) for v in A)
        b_str = '; '.join(str(v) for v in B)

        col_spec = '|c|' + 'c|' * k
        header = 'Túi I $\\backslash$ Túi II & ' + ' & '.join('$%s$' % y_v for y_v in B) + ' \\\\'
        rows = [header, '\\hline']
        for x_v in A:
            row_cells = ['$%s$' % x_v] + ['$(%s, %s)$' % (x_v, y_v) for y_v in B]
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

        if m == k:
            noidungcauhoi = (
                'Có hai túi I và II, mỗi túi chứa $%s$ tấm thẻ được đánh số $%s$. Rút ngẫu nhiên từ mỗi túi ra một tấm thẻ và nhân hai số ghi trên hai tấm thẻ với nhau.'
                % (m, a_str)
            )
            loigiai_nb_1 = 'Ta lập bảng liệt kê không gian mẫu $\\Omega$:%sMỗi túi có $%s$ tấm thẻ nên không gian mẫu $\\Omega$ gồm $%s \\cdot %s = %s$ cặp số đồng khả năng.' % (bang_mau, m, m, k, total)
        else:
            noidungcauhoi = (
                'Có hai túi đựng các tấm thẻ: túi I chứa $%s$ tấm thẻ đánh số $%s$; túi II chứa $%s$ tấm thẻ đánh số $%s$. Rút ngẫu nhiên từ mỗi túi ra một tấm thẻ và nhân hai số ghi trên hai tấm thẻ với nhau.'
                % (m, a_str, k, b_str)
            )
            loigiai_nb_1 = 'Ta lập bảng liệt kê không gian mẫu $\\Omega$:%sTúi I có $%s$ tấm thẻ và túi II có $%s$ tấm thẻ nên không gian mẫu $\\Omega$ gồm $%s \\cdot %s = %s$ cặp số đồng khả năng.' % (bang_mau, m, k, m, k, total)

        nb_da_1_d = '\\True Không gian mẫu của phép thử có $%s$ phần tử' % total
        nb_da_1_s = 'Không gian mẫu của phép thử có $%s$ phần tử' % wrong_total
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

        # TH: số lẻ / số chẵn
        par_mode = random.choice(['lẻ', 'chẵn'])
        if par_mode == 'lẻ':
            fav_a = [p for p in pairs if (p[0] * p[1]) % 2 == 1]
            a_note = 'Tích hai số là số lẻ khi cả hai số đều lẻ'
        else:
            fav_a = [p for p in pairs if (p[0] * p[1]) % 2 == 0]
            a_note = 'Tích hai số là số chẵn khi có ít nhất một số chẵn'
        pa = fmt_frac(len(fav_a), total)
        pa_w = pick_wrong_frac(len(fav_a), total)
        pa_step = '\\dfrac{%s}{%s}' % (len(fav_a), total) if pa == '\\dfrac{%s}{%s}' % (len(fav_a), total) else '\\dfrac{%s}{%s} = %s' % (len(fav_a), total, pa)
        th_da_1_d = '\\True Xác suất của biến cố $A$: ``Kết quả là một số %s\'\' bằng $%s$' % (par_mode, pa)
        th_da_1_s = 'Xác suất của biến cố $A$: ``Kết quả là một số %s\'\' bằng $%s$' % (par_mode, pa_w)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            '%s: $%s$, suy ra $n(A) = %s$.\\\\\n'
            'Vậy $P(A) = %s$.'
            % (a_note, '; '.join('(%s, %s)' % p for p in fav_a), len(fav_a), pa_step)
        )

        # VD: 1 hoặc số nguyên tố / số nguyên tố
        vd_mode = random.choice(['one_or_prime', 'prime'])
        if vd_mode == 'one_or_prime':
            fav_b = [p for p in pairs if p[0] * p[1] == 1 or is_prime_int(p[0] * p[1])]
            b_desc = 'Kết quả là $1$ hoặc một số nguyên tố'
        else:
            fav_b = [p for p in pairs if is_prime_int(p[0] * p[1])]
            b_desc = 'Kết quả là một số nguyên tố'
        pb = fmt_frac(len(fav_b), total)
        pb_w = pick_wrong_frac(len(fav_b), total)
        pb_step = '\\dfrac{%s}{%s}' % (len(fav_b), total) if pb == '\\dfrac{%s}{%s}' % (len(fav_b), total) else '\\dfrac{%s}{%s} = %s' % (len(fav_b), total, pb)
        vd_da_1_d = '\\True Xác suất của biến cố $B$: ``%s\'\' bằng $%s$' % (b_desc, pb)
        vd_da_1_s = 'Xác suất của biến cố $B$: ``%s\'\' bằng $%s$' % (b_desc, pb_w)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            'Các kết quả thuận lợi cho biến cố $B$ là $%s$, suy ra $n(B) = %s$.\\\\\n'
            'Vậy $P(B) = %s$.'
            % ('; '.join('(%s, %s)' % p for p in fav_b), len(fav_b), pb_step)
        )

        # VDC: số chính phương
        fav_c = [p for p in pairs if is_square_int(p[0] * p[1])]
        sq_vals = sorted(set(p[0] * p[1] for p in fav_c))
        pc = fmt_frac(len(fav_c), total)
        pc_w = pick_wrong_frac(len(fav_c), total)
        pc_step = '\\dfrac{%s}{%s}' % (len(fav_c), total) if pc == '\\dfrac{%s}{%s}' % (len(fav_c), total) else '\\dfrac{%s}{%s} = %s' % (len(fav_c), total, pc)
        vdc_da_1_d = '\\True Xác suất của biến cố $C$: ``Kết quả là một số chính phương\'\' bằng $%s$' % pc
        vdc_da_1_s = 'Xác suất của biến cố $C$: ``Kết quả là một số chính phương\'\' bằng $%s$' % pc_w
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            'Các kết quả có tích là số chính phương ($%s$) là: $%s$, suy ra $n(C) = %s$.\\\\\n'
            'Vậy $P(C) = %s$.'
            % ('; '.join(str(v) for v in sq_vals), '; '.join('(%s, %s)' % p for p in fav_c), len(fav_c), pc_step)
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
