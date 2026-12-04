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


def _fmt_dec(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        f_val = float(val)
        if round(f_val, 6) == f_val:
            s = ('%g' % f_val).replace('.', ',')
            return s
        return '\\frac{%s}{%s}' % (val.numerator, val.denominator)
    s = ('%g' % val) if isinstance(val, float) else str(val)
    return s.replace('.', ',')

def _fmt_frac(fr):
    if fr.denominator == 1:
        return str(fr.numerator)
    if fr.numerator < 0:
        return '-\\frac{%s}{%s}' % (abs(fr.numerator), fr.denominator)
    return '\\frac{%s}{%s}' % (fr.numerator, fr.denominator)

def _fmt_signed_frac(fr):
    if fr.denominator == 1:
        return str(fr.numerator)
    return '\\frac{%s}{%s}' % (fr.numerator, fr.denominator)
def bt_dang19_p2_b2_c1_ds7(self):
    # Dạng 19: Bài toán thực tế - Chuyển động của ca nô trên dòng nước (kèm hình TikZ)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        v_rieng_int = random.choice([22, 24, 26, 28])
        v_rieng = Fraction(v_rieng_int * 10 + 5, 10)
        v_nuoc_ng = random.choice([2, 3])
        v_nuoc_tu = random.choice([1, 3])
        v_nuoc = Fraction(v_nuoc_ng * 4 + v_nuoc_tu, 4)
        t_xuoi = Fraction(random.choice([12, 15, 16, 18]), 10)

        v_xuoi = v_rieng + v_nuoc
        quang_duong = v_xuoi * t_xuoi
        v_nguoc = v_rieng - v_nuoc
        t_nguoc = quang_duong / v_nguoc

        tikz_river = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0) -- (6,0);\n'
            '\\fill (0,0) circle (1pt) node[below=4pt] {Bến $A$};\n'
            '\\fill (6,0) circle (1pt) node[below=4pt] {Bến $B$};\n'
            '\\draw[->, line width=1pt] (1.5,0.4) -- (4.5,0.4) node[midway, above] {Chiều dòng nước ($%s\\frac{%s}{4}$ km/h)};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (v_nuoc_ng, v_nuoc_tu)

        noidungcauhoi = ('''Một ca nô xuôi dòng từ bến $A$ đến bến $B$ mất $%s$ giờ. Biết vận tốc của ca nô khi nước yên lặng là $%s$ km/h và vận tốc của dòng nước là $%s\\frac{%s}{4}$ km/h.\\
%s''' % (_fmt_dec(t_xuoi), _fmt_dec(v_rieng), v_nuoc_ng, v_nuoc_tu, tikz_river))

        m1_d = '\\True Vận tốc của ca nô khi xuôi dòng là $%s$ km/h' % _fmt_dec(v_xuoi)
        m1_s = 'Vận tốc của ca nô khi xuôi dòng là $%s$ km/h' % _fmt_dec(v_nguoc)
        lg_m1_d = '''Đổi $%s\\frac{%s}{4} = %s$ km/h. Vận tốc xuôi dòng của ca nô là $%s + %s = %s$ (km/h). Do đó mệnh đề đúng.''' % (v_nuoc_ng, v_nuoc_tu, _fmt_dec(v_nuoc), _fmt_dec(v_rieng), _fmt_dec(v_nuoc), _fmt_dec(v_xuoi))
        lg_m1_s = '''Khi xuôi dòng, vận tốc ca nô bằng tổng vận tốc riêng và vận tốc dòng nước: $%s + %s = %s$ (km/h). Do đó mệnh đề sai.''' % (_fmt_dec(v_rieng), _fmt_dec(v_nuoc), _fmt_dec(v_xuoi))

        m2_d = '\\True Quãng đường sông từ bến $A$ đến bến $B$ dài $%s$ km' % _fmt_dec(quang_duong)
        m2_s = 'Quãng đường sông từ bến $A$ đến bến $B$ dài $%s$ km' % _fmt_dec(v_rieng * t_xuoi)
        lg_m2_d = '''Quãng đường sông $AB$ dài là $%s \\cdot %s = %s$ (km). Do đó mệnh đề đúng.''' % (_fmt_dec(v_xuoi), _fmt_dec(t_xuoi), _fmt_dec(quang_duong))
        lg_m2_s = '''Quãng đường $AB$ phải tính theo vận tốc xuôi dòng: $%s \\cdot %s = %s$ (km). Do đó mệnh đề sai.''' % (_fmt_dec(v_xuoi), _fmt_dec(t_xuoi), _fmt_dec(quang_duong))

        m3_d = '\\True Khi ca nô chạy ngược dòng từ $B$ về $A$, vận tốc của ca nô là $%s$ km/h' % _fmt_dec(v_nguoc)
        m3_s = 'Khi ca nô chạy ngược dòng từ $B$ về $A$, vận tốc của ca nô là $%s$ km/h' % _fmt_dec(v_rieng)
        lg_m3_d = '''Vận tốc ngược dòng của ca nô là $%s - %s = %s$ (km/h). Do đó mệnh đề đúng.''' % (_fmt_dec(v_rieng), _fmt_dec(v_nuoc), _fmt_dec(v_nguoc))
        lg_m3_s = '''Khi ngược dòng, ca nô bị dòng nước cản lại nên vận tốc là $%s - %s = %s$ (km/h). Do đó mệnh đề sai.''' % (_fmt_dec(v_rieng), _fmt_dec(v_nuoc), _fmt_dec(v_nguoc))

        m4_d = '\\True Thời gian ca nô đi ngược dòng từ $B$ về $A$ nhiều hơn thời gian đi xuôi dòng từ $A$ đến $B$'
        m4_s = 'Thời gian ca nô đi ngược dòng từ $B$ về $A$ bằng thời gian đi xuôi dòng từ $A$ đến $B$'
        lg_m4_d = '''Vì trên cùng quãng đường $AB$, vận tốc ngược dòng ($%s$ km/h) nhỏ hơn vận tốc xuôi dòng ($%s$ km/h) nên thời gian đi ngược dòng ($\\frac{%s}{%s}$ giờ) lớn hơn thời gian đi xuôi dòng ($%s$ giờ). Do đó mệnh đề đúng.''' % (_fmt_dec(v_nguoc), _fmt_dec(v_xuoi), t_nguoc.numerator, t_nguoc.denominator, _fmt_dec(t_xuoi))
        lg_m4_s = '''Vì vận tốc ngược dòng nhỏ hơn vận tốc xuôi dòng nên thời gian đi ngược dòng phải nhiều hơn thời gian đi xuôi dòng. Do đó mệnh đề sai.'''

        list_m1, list_m2, list_m3, list_m4 = [m1_d, m1_s], [m2_d, m2_s], [m3_d, m3_s], [m4_d, m4_s]
        while True:
            i1, i2, i3, i4 = random.choice([0,1]), random.choice([0,1]), random.choice([0,1]), random.choice([0,1])
            ans_list = [list_m1[i1], list_m2[i2], list_m3[i3], list_m4[i4]]
            sol_list = [lg_m1_d if i1==0 else lg_m1_s, lg_m2_d if i2==0 else lg_m2_s, lg_m3_d if i3==0 else lg_m3_s, lg_m4_d if i4==0 else lg_m4_s]
            if 1 <= sum('\\True' in a for a in ans_list) <= 3:
                break
        combined = list(zip(ans_list, sol_list))
        random.shuffle(combined)
        sh_ans, sh_sol = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sh_ans[0]) + '}\n'
               '{' + str(sh_ans[1]) + '}\n'
               '{' + str(sh_ans[2]) + '}\n'
               '{' + str(sh_ans[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(sh_sol[0]) + '\n'
               '\\item ' + str(sh_sol[1]) + '\n'
               '\\item ' + str(sh_sol[2]) + '\n'
               '\\item ' + str(sh_sol[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
