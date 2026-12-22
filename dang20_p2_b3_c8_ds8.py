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

def fmt_dec(val, places=2):
    if isinstance(val, Fraction):
        val = Decimal(val.numerator) / Decimal(val.denominator)
    else:
        val = Decimal(str(val))
    d = val.quantize(Decimal('1.' + '0'*places) if places > 0 else Decimal('1'), rounding=ROUND_HALF_UP)
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def fmt_frac(num, den):
    f = Fraction(num, den)
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang20_p2_b3_c8_ds8(self):
    # Dạng 20: Chọn ngẫu nhiên 2 lá bài từ bộ bài Tây 52 lá
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        quan = random.choice(['Át', 'K', 'Q', 'J'])
        chat = random.choice(['Cơ', 'Rô', 'Chuồn', 'Bích'])
        mau, chat_mau = random.choice([('đỏ', 'Cơ hoặc Rô'), ('đen', 'Chuồn hoặc Bích')])

        noidungcauhoi = (
            'Từ một bộ bài Tây tiêu chuẩn gồm $%s$ lá (gồm $4$ chất: Cơ, Rô, Chuồn, Bích; mỗi chất có $13$ lá từ Át đến K), bạn Nam rút ngẫu nhiên đồng thời $2$ lá bài. Xét tính đúng sai của các khẳng định sau:'
            % 52
        )

        # Ý 1 (NB)
        nb_mode = random.choice(['total', 'same_suit_any', 'same_color_any'])
        if nb_mode == 'total':
            nb_da_1_d = '\\True Có tất cả $1\\,326$ kết quả có thể xảy ra khi rút $2$ lá bài'
            nb_da_1_s = 'Có tất cả $2\\,652$ kết quả có thể xảy ra khi rút $2$ lá bài'
            loigiai_nb_1 = 'Số cách chọn ngẫu nhiên đồng thời $2$ lá bài từ $52$ lá là $\\dfrac{52 \\cdot 51}{2} = 1\\,326$ (cách).'
        elif nb_mode == 'same_suit_any':
            nb_da_1_d = '\\True Có tất cả $312$ kết quả mà $2$ lá bài rút được có cùng chất'
            nb_da_1_s = 'Có tất cả $156$ kết quả mà $2$ lá bài rút được có cùng chất'
            loigiai_nb_1 = 'Mỗi chất có $13$ lá nên có $\\dfrac{13 \\cdot 12}{2} = 78$ cách chọn $2$ lá cùng chất. Với $4$ chất, có $4 \\cdot 78 = 312$ (cách).'
        else:
            nb_da_1_d = '\\True Có tất cả $650$ kết quả mà $2$ lá bài rút được có cùng màu'
            nb_da_1_s = 'Có tất cả $325$ kết quả mà $2$ lá bài rút được có cùng màu'
            loigiai_nb_1 = 'Mỗi màu (đỏ hoặc đen) có $26$ lá nên có $\\dfrac{26 \\cdot 25}{2} = 325$ cách chọn $2$ lá cùng màu đó. Với $2$ màu, có $2 \\cdot 325 = 650$ (cách).'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

        # Ý 2 (TH)
        th_mode = random.choice(['rank', 'face', 'even', 'max_k'])
        if th_mode == 'rank':
            th_da_1_d = '\\True Xác suất để rút được $2$ lá bài cùng là quân %s là $\\dfrac{1}{221}$' % quan
            th_da_1_s = 'Xác suất để rút được $2$ lá bài cùng là quân %s là $\\dfrac{1}{169}$' % quan
            loigiai_th_1 = (
                'Trong bộ bài có $4$ lá %s nên số cách chọn $2$ lá %s là $\\dfrac{4 \\cdot 3}{2} = 6$ (cách).\\\\ '
                'Xác suất của biến cố đó là $\\dfrac{6}{1\\,326} = \\dfrac{1}{221}$.'
                % (quan, quan)
            )
        elif th_mode == 'face':
            th_da_1_d = '\\True Xác suất để rút được $2$ lá bài đều là lá hình người (J, Q, K) là $\\dfrac{11}{221}$'
            th_da_1_s = 'Xác suất để rút được $2$ lá bài đều là lá hình người (J, Q, K) là $\\dfrac{3}{221}$'
            loigiai_th_1 = (
                'Trong bộ bài có $12$ lá hình người (J, Q, K) nên số cách chọn $2$ lá hình người là $\\dfrac{12 \\cdot 11}{2} = 66$ (cách).\\\\ '
                'Xác suất của biến cố đó là $\\dfrac{66}{1\\,326} = \\dfrac{11}{221}$.'
            )
        elif th_mode == 'even':
            th_da_1_d = '\\True Xác suất để rút được $2$ lá bài đều mang số chẵn ($2; 4; 6; 8; 10$) là $\\dfrac{95}{663}$'
            th_da_1_s = 'Xác suất để rút được $2$ lá bài đều mang số chẵn ($2; 4; 6; 8; 10$) là $\\dfrac{5}{34}$'
            loigiai_th_1 = (
                'Có $5 \\cdot 4 = 20$ lá mang số chẵn, nên số cách chọn $2$ lá số chẵn là $\\dfrac{20 \\cdot 19}{2} = 190$ (cách).\\\\ '
                'Xác suất của biến cố đó là $\\dfrac{190}{1\\,326} = \\dfrac{95}{663}$.'
            )
        else:
            k_max = random.choice([4, 5, 6])
            n_cards = 4 * (k_max - 1)
            ways = n_cards * (n_cards - 1) // 2
            p_str = fmt_frac(ways, 1326)
            p_wrong = fmt_frac(ways + 6, 1326)
            th_da_1_d = '\\True Xác suất để rút được $2$ lá bài đều mang số từ $2$ đến $%s$ là $%s$' % (k_max, p_str)
            th_da_1_s = 'Xác suất để rút được $2$ lá bài đều mang số từ $2$ đến $%s$ là $%s$' % (k_max, p_wrong)
            loigiai_th_1 = (
                'Các số từ $2$ đến $%s$ gồm $%s$ giá trị nên có $4 \\cdot %s = %s$ lá bài. Số cách chọn $2$ lá như vậy là $\\dfrac{%s \\cdot %s}{2} = %s$ (cách).\\\\ '
                'Xác suất của biến cố đó là $\\dfrac{%s}{1\\,326} = %s$.'
                % (k_max, k_max - 1, k_max - 1, n_cards, n_cards, n_cards - 1, ways, ways, p_str)
            )
        list_th_da_1 = [th_da_1_d, th_da_1_s]

        # Ý 3 (VD)
        vd_mode = random.choice(['suit', 'color', 'diff_color'])
        if vd_mode == 'suit':
            vd_da_1_d = '\\True Xác suất để rút được $2$ lá bài cùng chất %s là $\\dfrac{1}{17}$' % chat
            vd_da_1_s = 'Xác suất để rút được $2$ lá bài cùng chất %s là $\\dfrac{1}{13}$' % chat
            loigiai_vd_1 = (
                'Chất %s có $13$ lá bài nên số cách chọn $2$ lá cùng chất %s là $\\dfrac{13 \\cdot 12}{2} = 78$ (cách).\\\\ '
                'Xác suất của biến cố đó là $\\dfrac{78}{1\\,326} = \\dfrac{1}{17}$.'
                % (chat, chat)
            )
        elif vd_mode == 'color':
            vd_da_1_d = '\\True Xác suất để rút được $2$ lá bài cùng màu %s (%s) là $\\dfrac{25}{102}$' % (mau, chat_mau)
            vd_da_1_s = 'Xác suất để rút được $2$ lá bài cùng màu %s (%s) là $\\dfrac{1}{4}$' % (mau, chat_mau)
            loigiai_vd_1 = (
                'Màu %s có $26$ lá bài nên số cách chọn $2$ lá cùng màu %s là $\\dfrac{26 \\cdot 25}{2} = 325$ (cách).\\\\ '
                'Xác suất của biến cố đó là $\\dfrac{325}{1\\,326} = \\dfrac{25}{102}$.'
                % (mau, mau)
            )
        else:
            vd_da_1_d = '\\True Xác suất để rút được $1$ lá màu đỏ và $1$ lá màu đen là $\\dfrac{26}{51}$'
            vd_da_1_s = 'Xác suất để rút được $1$ lá màu đỏ và $1$ lá màu đen là $\\dfrac{1}{2}$'
            loigiai_vd_1 = (
                'Bộ bài có $26$ lá màu đỏ và $26$ lá màu đen nên số cách chọn $1$ lá đỏ và $1$ lá đen là $26 \\cdot 26 = 676$ (cách).\\\\ '
                'Xác suất của biến cố đó là $\\dfrac{676}{1\\,326} = \\dfrac{26}{51}$.'
            )
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

        # Ý 4 (VDC)
        vdc_mode = random.choice(['face', 'suit', 'color', 'ace_k'])
        if vdc_mode == 'face':
            vdc_da_1_d = '\\True Xác suất để trong $2$ lá bài rút được có ít nhất một lá hình người (J, Q, K) bằng $\\dfrac{7}{17}$'
            vdc_da_1_s = 'Xác suất để trong $2$ lá bài rút được có ít nhất một lá hình người (J, Q, K) bằng $\\dfrac{3}{13}$'
            loigiai_vdc_1 = (
                'Bộ bài có $12$ lá hình người (J, Q, K) và $40$ lá không phải hình người.\\\\ '
                'Số cách chọn $2$ lá đều không phải hình người là $\\dfrac{40 \\cdot 39}{2} = 780$ (cách).\\\\ '
                'Xác suất của biến cố đối là $\\dfrac{780}{1\\,326} = \\dfrac{10}{17}$. Vậy xác suất cần tìm là $1 - \\dfrac{10}{17} = \\dfrac{7}{17}$.'
            )
        elif vdc_mode == 'suit':
            vdc_da_1_d = '\\True Xác suất để trong $2$ lá bài rút được có ít nhất một lá chất %s bằng $\\dfrac{15}{34}$' % chat
            vdc_da_1_s = 'Xác suất để trong $2$ lá bài rút được có ít nhất một lá chất %s bằng $\\dfrac{1}{2}$' % chat
            loigiai_vdc_1 = (
                'Bộ bài có $13$ lá chất %s và $39$ lá không phải chất %s.\\\\ '
                'Số cách chọn $2$ lá đều không phải chất %s là $\\dfrac{39 \\cdot 38}{2} = 741$ (cách).\\\\ '
                'Xác suất của biến cố đối là $\\dfrac{741}{1\\,326} = \\dfrac{19}{34}$. Vậy xác suất cần tìm là $1 - \\dfrac{19}{34} = \\dfrac{15}{34}$.'
                % (chat, chat, chat)
            )
        elif vdc_mode == 'color':
            vdc_da_1_d = '\\True Xác suất để trong $2$ lá bài rút được có ít nhất một lá màu %s bằng $\\dfrac{77}{102}$' % mau
            vdc_da_1_s = 'Xác suất để trong $2$ lá bài rút được có ít nhất một lá màu %s bằng $\\dfrac{3}{4}$' % mau
            loigiai_vdc_1 = (
                'Bộ bài có $26$ lá màu %s và $26$ lá khác màu %s.\\\\ '
                'Số cách chọn $2$ lá đều không phải màu %s là $\\dfrac{26 \\cdot 25}{2} = 325$ (cách).\\\\ '
                'Xác suất của biến cố đối là $\\dfrac{325}{1\\,326} = \\dfrac{25}{102}$. Vậy xác suất cần tìm là $1 - \\dfrac{25}{102} = \\dfrac{77}{102}$.'
                % (mau, mau, mau)
            )
        else:
            vdc_da_1_d = '\\True Xác suất để trong $2$ lá bài rút được có ít nhất một lá Át hoặc một lá K bằng $\\dfrac{65}{221}$'
            vdc_da_1_s = 'Xác suất để trong $2$ lá bài rút được có ít nhất một lá Át hoặc một lá K bằng $\\dfrac{2}{13}$'
            loigiai_vdc_1 = (
                'Bộ bài có $8$ lá Át hoặc K và $44$ lá còn lại.\\\\ '
                'Số cách chọn $2$ lá đều không phải Át hay K là $\\dfrac{44 \\cdot 43}{2} = 946$ (cách).\\\\ '
                'Xác suất của biến cố đối là $\\dfrac{946}{1\\,326} = \\dfrac{156}{221}$? Khoan: $\\dfrac{946}{1326} = \\dfrac{473}{663}$.'
            )
            # Sửa phân số chính xác: 1 - 946/1326 = 380/1326 = 190/663
            vdc_da_1_d = '\\True Xác suất để trong $2$ lá bài rút được có ít nhất một lá Át hoặc một lá K bằng $\\dfrac{190}{663}$'
            vdc_da_1_s = 'Xác suất để trong $2$ lá bài rút được có ít nhất một lá Át hoặc một lá K bằng $\\dfrac{2}{13}$'
            loigiai_vdc_1 = (
                'Bộ bài có $8$ lá Át hoặc K và $44$ lá còn lại.\\\\ '
                'Số cách chọn $2$ lá đều không phải Át hay K là $\\dfrac{44 \\cdot 43}{2} = 946$ (cách).\\\\ '
                'Xác suất của biến cố đối là $\\dfrac{946}{1\\,326} = \\dfrac{473}{663}$. Vậy xác suất cần tìm là $1 - \\dfrac{473}{663} = \\dfrac{190}{663}$.'
            )
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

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