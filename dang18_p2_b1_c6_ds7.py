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

def fmt_vn(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.numerator < 0:
            return '-\\frac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\frac{%s}{%s}' % (val.numerator, val.denominator)
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def fmt_int_vn(n):
    s = f"{int(n):,}".replace(",", "\\,")
    return s

def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang18_p2_b1_c6_ds7(self):
    # Dạng 18: Ứng dụng trong ẩm thực và chế biến (Điều chỉnh định lượng công thức)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        n_old = 4
        n_new = random.choice([6, 10, 12, 14])
        bot_old = random.choice([180, 200, 220])
        duong_old = random.choice([120, 140, 160])
        bot_new = (bot_old * n_new) // n_old
        duong_new = (duong_old * n_new) // n_old
        f_ratio = Fraction(duong_old, bot_old)
        str_ratio = fmt_vn(f_ratio)

        noidungcauhoi = (
            '''Công thức làm bánh bông lan chuẩn cho $%s$ người ăn cần dùng $%s\\text{ g}$ bột mì và $%s\\text{ g}$ đường. Lan muốn làm bánh theo đúng hương vị chuẩn này cho bữa tiệc gia đình gồm $%s$ người ăn. Xét tính đúng sai của các khẳng định sau:'''
            % (n_old, bot_old, duong_old, n_new)
        )

        nb_da_1_d = '\\True Lượng bột mì cần dùng tỉ lệ thuận với số người ăn nên ta có tỉ lệ thức $\\frac{%s}{%s} = \\frac{%s}{x}$ (với $x$ là khối lượng bột mì cần tìm, tính bằng gam)' % (n_old, n_new, bot_old)
        nb_da_1_s = 'Lượng bột mì cần dùng tỉ lệ nghịch với số người ăn nên ta có tỉ lệ thức $\\frac{%s}{%s} = \\frac{x}{%s}$ (với $x$ là khối lượng bột mì cần tìm, tính bằng gam)' % (n_old, n_new, bot_old)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            '''Vì khẩu phần mỗi người ăn như nhau nên khối lượng bột mì tỉ lệ thuận với số người ăn. Do đó tỉ số số người ăn bằng tỉ số khối lượng bột mì tương ứng: $\\frac{%s}{%s} = \\frac{%s}{x}$.'''
            % (n_old, n_new, bot_old)
        )

        th_da_1_d = '\\True Lan cần chuẩn bị $%s\\text{ g}$ bột mì cho $%s$ người ăn' % (bot_new, n_new)
        th_da_1_s = 'Lan cần chuẩn bị $%s\\text{ g}$ bột mì cho $%s$ người ăn' % (bot_new + 60, n_new)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            '''Từ tỉ lệ thức $\\frac{%s}{%s} = \\frac{%s}{x} \\Rightarrow x = \\frac{%s \\cdot %s}{%s} = %s\\text{ (g)}$.'''
            % (n_old, n_new, bot_old, n_new, bot_old, n_old, bot_new)
        )

        vd_da_1_d = '\\True Lượng đường cần dùng cho $%s$ người ăn là $%s\\text{ g}$' % (n_new, duong_new)
        vd_da_1_s = 'Lượng đường cần dùng cho $%s$ người ăn là $%s\\text{ g}$' % (n_new, duong_new - 40)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            '''Gọi $y\\text{ (g)}$ là khối lượng đường cần dùng cho $%s$ người ăn. Ta có tỉ lệ thức $\\frac{%s}{%s} = \\frac{%s}{y} \\Rightarrow y = \\frac{%s \\cdot %s}{%s} = %s\\text{ (g)}$.'''
            % (n_new, n_old, n_new, duong_old, n_new, duong_old, n_old, duong_new)
        )

        vdc_da_1_d = '\\True Tỉ số giữa khối lượng đường và khối lượng bột mì trong mẻ bánh mới vẫn luôn bằng $%s$' % str_ratio
        vdc_da_1_s = 'Tỉ số giữa khối lượng đường và khối lượng bột mì trong mẻ bánh mới tăng gấp đôi so với công thức ban đầu'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            '''Tỉ số giữa khối lượng đường và khối lượng bột mì trong mẻ bánh mới là $\\frac{%s}{%s} = %s$, đúng bằng tỉ số $\\frac{%s}{%s} = %s$ trong công thức chuẩn ban đầu để giữ nguyên hương vị bánh.'''
            % (duong_new, bot_new, str_ratio, duong_old, bot_old, str_ratio)
        )

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            if 1 <= count_true_answers([nb_da_1, th_da_1, vd_da_1, vdc_da_1]) <= 3:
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
