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

def fmt_frac(fr):
    if fr.denominator == 1:
        return str(fr.numerator)
    return '\\frac{%s}{%s}' % (fr.numerator, fr.denominator)

def fmt_num(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        d = Decimal(str(val)).quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP).normalize()
        s = format(d, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    d = Decimal(str(val)).normalize()
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')
def bt_dang19_p2_b4_c9_hh8(self):
    # Dạng 19: Ứng dụng khung hình máy chiếu đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        d1 = 3.0
        d_them = random.choice([1.5, 3.0])
        d2 = d1 + d_them
        w1 = 1.6
        h1 = 0.9
        ti_so = d2 / d1
        w2 = w1 * ti_so
        h2 = h1 * ti_so
        S1 = w1 * h1
        S2 = w2 * h2
        tang_S = S2 - S1

        d1_str = fmt_num(d1)
        d_them_str = fmt_num(d_them)
        d2_str = fmt_num(d2)
        w1_str = fmt_num(w1)
        h1_str = fmt_num(h1)
        w2_str = fmt_num(w2)
        tang_S_str = fmt_num(tang_S)

        tabular_info = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|}\n'
            '\\hline\n'
            'Vị trí đặt máy & Khoảng cách tới màn & Chiều rộng khung hình & Chiều cao khung hình \\\\ \n'
            '\\hline\n'
            'Ban đầu & $%s\\text{ m}$ & $%s\\text{ m}$ & $%s\\text{ m}$ \\\\ \n'
            '\\hline\n'
            'Lúc sau & $%s\\text{ m}$ & $w_2$ & $h_2$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
            % (d1_str, w1_str, h1_str, d2_str)
        )

        noidungcauhoi = (
            '''Một máy chiếu đặt cách màn chiếu $%s\\text{ m}$ thì cho khung hình chữ nhật có chiều rộng $%s\\text{ m}$ và chiều cao $%s\\text{ m}$. Khi di chuyển máy chiếu lùi ra xa màn chiếu thêm $%s\\text{ m}$ (tia sáng biên tạo với trục máy chiếu các góc không đổi), khung hình mới vẫn giữ nguyên tỉ lệ chữ nhật ban đầu.\\n%s'''
            % (d1_str, w1_str, h1_str, d_them_str, tabular_info)
        )

        nb_da_1_d = '\\True Đường chéo của khung hình cũ và mới chia mỗi khung hình thành hai tam giác vuông đồng dạng với nhau'
        nb_da_1_s = 'Đường chéo của khung hình cũ và mới chia mỗi khung hình thành hai tam giác vuông không đồng dạng'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

        th_da_1_d = '\\True Khoảng cách mới từ máy chiếu đến màn chiếu là $%s\\text{ m}$' % d2_str
        th_da_1_s = 'Khoảng cách mới từ máy chiếu đến màn chiếu là $%s\\text{ m}$' % fmt_num(d2 + 1)
        list_th_da_1 = [th_da_1_d, th_da_1_s]

        vd_da_1_d = '\\True Chiều rộng $w_2$ của khung hình mới trên màn chiếu là $%s\\text{ m}$' % w2_str
        vd_da_1_s = 'Chiều rộng $w_2$ của khung hình mới trên màn chiếu là $%s\\text{ m}$' % fmt_num(w2 + 0.4)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

        vdc_da_1_d = '\\True Diện tích vùng chiếu sáng trên màn chiếu tăng thêm $%s\\text{ m}^2$' % tang_S_str
        vdc_da_1_s = 'Diện tích vùng chiếu sáng trên màn chiếu tăng thêm $%s\\text{ m}^2$' % fmt_num(tang_S + 0.5)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

        loigiai_nb_1 = (
            '''Vì khung hình mới giữ nguyên tỉ lệ chữ nhật ban đầu nên tỉ số giữa chiều rộng và chiều cao không đổi, tức là hai cạnh góc vuông của hai nửa khung hình tỉ lệ với nhau. Do đó hai tam giác vuông tạo bởi đường chéo của khung hình cũ và mới đồng dạng với nhau (hai cạnh góc vuông tỉ lệ).'''
        )
        loigiai_th_1 = (
            '''Khoảng cách mới từ máy chiếu đến màn chiếu là $d_2 = %s + %s = %s\\text{ m}$.'''
            % (d1_str, d_them_str, d2_str)
        )
        loigiai_vd_1 = (
            '''Do các tia sáng biên tạo với trục máy chiếu góc không đổi nên tỉ số kích thước khung hình bằng tỉ số khoảng cách chiếu: $\\frac{w_2}{%s} = \\frac{%s}{%s} = %s$. \\ Suy ra $w_2 = %s \\cdot %s = %s\\text{ m}$.'''
            % (w1_str, d2_str, d1_str, fmt_num(ti_so), w1_str, fmt_num(ti_so), w2_str)
        )
        loigiai_vdc_1 = (
            '''Diện tích khung hình ban đầu là $S_1 = %s \\cdot %s = %s\\text{ m}^2$. \\ Vì tỉ số đồng dạng giữa khung hình mới và cũ là $k = %s$ nên diện tích khung hình mới là $S_2 = S_1 \\cdot k^2 = %s \\cdot (%s)^2 = %s\\text{ m}^2$. \\ Diện tích vùng chiếu sáng tăng thêm là $S_2 - S_1 = %s - %s = %s\\text{ m}^2$.'''
            % (w1_str, h1_str, fmt_num(S1), fmt_num(ti_so), fmt_num(S1), fmt_num(ti_so), fmt_num(S2), fmt_num(S2), fmt_num(S1), tang_S_str)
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

        combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
        combined_th = list(zip([th_da_1], [loigiai_th_1]))
        combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
        combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))

        random.shuffle(combined_nb)
        random.shuffle(combined_th)
        random.shuffle(combined_vd)
        random.shuffle(combined_vdc)

        shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
        shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
        shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
        shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

        content = (
            '\\begin{minipage}{\\textwidth} \n'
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
            '\\end{ex}\n \\end{minipage}\n\n'
        )
        return content
