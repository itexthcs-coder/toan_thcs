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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP


def vn_num(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        s = ('%f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val).replace('.', ',')

def fmt_frac(f):
    if f.denominator == 1:
        return str(f.numerator)
    if f.numerator < 0:
        return '-\\frac{%s}{%s}' % (abs(f.numerator), f.denominator)
    return '\\frac{%s}{%s}' % (f.numerator, f.denominator)

def fmt_term(coef, deg, var='x', is_first=False):
    if coef == 0:
        return ''
    if isinstance(coef, Fraction):
        sign = '-' if coef < 0 else ('+' if not is_first else '')
        ac = abs(coef)
        if deg == 0:
            c_str = fmt_frac(ac)
        elif ac == 1:
            c_str = ''
        else:
            c_str = fmt_frac(ac)
    else:
        sign = '-' if coef < 0 else ('+' if not is_first else '')
        ac = abs(coef)
        if deg == 0:
            c_str = vn_num(ac)
        elif ac == 1:
            c_str = ''
        else:
            c_str = vn_num(ac)
    if deg == 0:
        v_str = ''
    elif deg == 1:
        v_str = var
    else:
        v_str = '%s^%s' % (var, deg)
    if is_first:
        return '%s%s%s' % (sign, c_str, v_str)
    else:
        return ' %s %s%s' % (sign, c_str, v_str)

def fmt_poly(terms, var='x', is_first=True):
    res = ''
    first = is_first
    for coef, deg in terms:
        if coef != 0:
            res += fmt_term(coef, deg, var, is_first=first)
            first = False
    return res if res else '0'

def bt_dang20_p2_b2_c7_ds7(self):
    # Dạng 20: Bài toán thực tế 5 - Chuyển động của quả bóng theo thời gian t
    a = -4.9
    t_cham = random.choice([3, 4, 5])
    b = round(4.9 * t_cham, 2)
    h1 = round(a * 1 + b * 1, 2)
    t_doi = t_cham - 1

    str_h = '-%st^2 + %st' % (vn_num(abs(a)), vn_num(b))

    noidungcauhoi = ('''Một quả bóng được đá lên từ mặt đất theo phương xiên góc. Độ cao $h$ (mét) của quả bóng so với mặt đất sau $t$ (giây) kể từ lúc đá được mô tả gần đúng bởi đa thức $h(t) = %s$.\\\\\\
    \\begin{center}
    \\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (O) at (0,0);
    \\coordinate (X) at (6,0);
    \\coordinate (Y) at (0,4);
    \\coordinate (P) at (4,0);
    \\coordinate (M) at (2,3);
    \\draw[->, line width=1pt] (O)--(X) node[below] {$t$ (giây)};
    \\draw[->, line width=1pt] (O)--(Y) node[left] {$h$ (mét)};
    \\draw[line width=1pt] (O) .. controls (1,4) and (3,4) .. (P);
    \\draw[line width=1pt, dashed] (2,0)--(M)--(0,3);
    \\fill (O) circle (1pt) node[below left] {$0$};
    \\fill (P) circle (1pt) node[below] {$%s$};
    \\fill (M) circle (1pt) node[above] {Đỉnh quỹ đạo};
    \\end{tikzpicture}
    \\end{center}''' % (str_h, t_cham))

    nb_da_1_d = '\\True Đa thức $h(t)$ là một đa thức bậc hai có hệ số cao nhất là $-%s$ và hệ số tự do bằng $0$' % vn_num(abs(a))
    nb_da_1_s = 'Đa thức $h(t)$ có bậc là $2$ và hệ số cao nhất là $%s$' % vn_num(b)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('''Đa thức $h(t) = %s$ đã thu gọn, hạng tử bậc cao nhất là $-%st^2$ nên bậc là $2$, hệ số cao nhất là $-%s$; không có hạng tử bậc $0$ nên hệ số tự do bằng $0$.'''
                    % (str_h, vn_num(abs(a)), vn_num(abs(a))))
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Tại thời điểm $t = 0$, $h(0) = 0$ cho biết quả bóng bắt đầu xuất phát từ mặt đất'
    th_da_1_s = 'Số $t = 0$ không phải là nghiệm của đa thức $h(t)$'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('''Vì $h(t)$ có hệ số tự do bằng $0$ nên $h(0) = -%s \\cdot 0^2 + %s \\cdot 0 = 0$, cho biết tại thời điểm ban đầu $t = 0$ giây quả bóng nằm ngay trên mặt đất.'''
                    % (vn_num(abs(a)), vn_num(b)))
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Độ cao của quả bóng tại thời điểm $t = 1$ giây và thời điểm $t = %s$ giây là bằng nhau và cùng bằng $%s$ mét' % (t_doi, vn_num(h1))
    vd_da_1_s = 'Độ cao của quả bóng tại thời điểm $t = 1$ giây là $%s$ mét' % vn_num(b)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('''Ta có $h(1) = -%s \\cdot 1^2 + %s \\cdot 1 = %s$ (mét) và $h(%s) = -%s \\cdot %s^2 + %s \\cdot %s = -%s + %s = %s$ (mét).\\\\
    Vậy độ cao tại hai thời điểm này bằng nhau và cùng bằng $%s$ mét.'''
                    % (vn_num(abs(a)), vn_num(b), vn_num(h1),
                       t_doi, vn_num(abs(a)), t_doi, vn_num(b), t_doi,
                       vn_num(round(abs(a)*(t_doi**2), 2)), vn_num(round(b*t_doi, 2)), vn_num(h1), vn_num(h1)))
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Nghiệm dương của đa thức $h(t)$ là $t = %s$, có ý nghĩa là sau $%s$ giây kể từ lúc đá, quả bóng chạm đất trở lại' % (t_cham, t_cham)
    vdc_da_1_s = 'Sau $%s$ giây kể từ lúc đá, quả bóng vẫn đang ở độ cao $%s$ mét' % (t_cham, vn_num(b))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('''Quả bóng chạm đất trở lại khi $h(t) = 0$ ($t > 0$). Thử $t = %s$, ta có $h(%s) = -%s \\cdot %s^2 + %s \\cdot %s = -%s + %s = 0$.\\\\
    Vậy nghiệm dương của đa thức $h(t)$ là $t = %s$, cho biết sau $%s$ giây kể từ lúc đá, quả bóng rơi chạm đất trở lại.'''
                     % (t_cham, t_cham, vn_num(abs(a)), t_cham, vn_num(b), t_cham,
                        vn_num(round(abs(a)*(t_cham**2), 2)), vn_num(round(b*t_cham, 2)), t_cham, t_cham))
    list_vdc_2 = [loigiai_vdc_1]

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
