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

def bt_dang2_p2_b1_c6_ds7(self):
    # Dạng 2: Phân tích bản chất định nghĩa tỉ lệ thức và điều kiện tồn tại
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([3, 4, 5, 6])
        m_val = Decimal(random.choice([2, 4, 6, 8])) / Decimal(10)
        n_val = m_val * k
        p_val = random.choice([2, 3, 5])
        q_val = p_val * k
        str_m = fmt_vn(m_val)
        str_n = fmt_vn(n_val)

        noidungcauhoi = (
            '''Cho biểu thức có dạng $\\frac{m}{n} = \\frac{p}{q}$ với $m, n, p, q$ là các số hữu tỉ. Xét tính đúng sai của các khẳng định sau:'''
        )

        nb_da_1_d = '\\True Nếu $m = %s$; $n = %s$; $p = %s$; $q = %s$ thì biểu thức trên là một tỉ lệ thức nhưng không phải là đẳng thức giữa hai phân số' % (str_m, str_n, p_val, q_val)
        nb_da_1_s = 'Nếu $m = %s$; $n = %s$; $p = %s$; $q = %s$ thì biểu thức trên vừa là tỉ lệ thức vừa là đẳng thức giữa hai phân số' % (str_m, str_n, p_val, q_val)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            '''Ta có $\\frac{%s}{%s} = \\frac{1}{%s}$ và $\\frac{%s}{%s} = \\frac{1}{%s}$ nên $\\frac{%s}{%s} = \\frac{%s}{%s}$ là một tỉ lệ thức. Tuy nhiên, vì $%s$ và $%s$ không phải là số nguyên nên $\\frac{%s}{%s}$ không phải là một phân số.'''
            % (str_m, str_n, k, p_val, q_val, k, str_m, str_n, p_val, q_val, str_m, str_n, str_m, str_n)
        )

        th_da_1_d = '\\True Điều kiện bắt buộc để tồn tại tỉ lệ thức $\\frac{m}{n} = \\frac{p}{q}$ là $n \\neq 0$ và $q \\neq 0$'
        th_da_1_s = 'Điều kiện bắt buộc để tồn tại tỉ lệ thức $\\frac{m}{n} = \\frac{p}{q}$ là cả bốn số $m, n, p, q$ đều phải khác $0$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            '''Trong một tỉ số $\\frac{a}{b}$, chỉ cần điều kiện mẫu số $b \\neq 0$. Do đó để tồn tại tỉ lệ thức $\\frac{m}{n} = \\frac{p}{q}$ chỉ cần $n \\neq 0$ và $q \\neq 0$ (tử số $m$ và $p$ có thể bằng $0$).'''
        )

        vd_da_1_d = '\\True Nếu $m = 0$ và $p = 0$ (với $n, q \\neq 0$) thì $\\frac{m}{n} = \\frac{p}{q}$ vẫn là một tỉ lệ thức hợp lệ'
        vd_da_1_s = 'Nếu $m = 0$ và $p = 0$ (với $n, q \\neq 0$) thì $\\frac{m}{n} = \\frac{p}{q}$ không phải là tỉ lệ thức'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            '''Khi $m = 0, p = 0$ và $n, q \\neq 0$, ta có hai tỉ số $\\frac{0}{n} = 0$ và $\\frac{0}{q} = 0$. Đây là đẳng thức của hai tỉ số bằng nhau nên $\\frac{0}{n} = \\frac{0}{q}$ là một tỉ lệ thức hợp lệ.'''
        )

        vdc_da_1_d = '\\True Mọi đẳng thức giữa hai phân số đều là tỉ lệ thức, nhưng không phải mọi tỉ lệ thức đều là đẳng thức giữa hai phân số'
        vdc_da_1_s = 'Khái niệm tỉ lệ thức và khái niệm đẳng thức giữa hai phân số là hoàn toàn đồng nhất với nhau'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            '''Mỗi phân số $\\frac{a}{b}$ ($a, b \\in \\mathbb{Z}, b \\neq 0$) đều là một tỉ số của hai số hữu tỉ nên đẳng thức giữa hai phân số luôn là tỉ lệ thức. Ngược lại, tỉ lệ thức có thể lập từ các tỉ số của số thập phân hoặc phân số nên không nhất thiết là đẳng thức giữa hai phân số.'''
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
