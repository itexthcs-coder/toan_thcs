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

def fmt_vn(val, dec=2):
    d = Decimal(str(val)).quantize(Decimal('1.' + '0'*dec) if dec > 0 else Decimal('1'), rounding=ROUND_HALF_UP)
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def bt_dang2_p4_b1_c1_ds7(self):
    # Dạng 2: Quy đổi đơn vị và sắp xếp số hữu tỉ âm/dương qua bài toán độ cao địa hình
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        m_tl = random.choice([86, 92, 105, 114])
        km_tl = Decimal(str(-m_tl)) / Decimal('1000')
        str_km_tl = fmt_vn(km_tl, 3)

        km_rm = Decimal(str(-random.choice([10994, 10850, 11022]))) / Decimal('1000')
        str_km_rm = fmt_vn(km_rm, 3)

        tu_bd = random.choice([27, 29, 31, 33])
        km_bd = Decimal(str(-tu_bd)) / Decimal('25')
        str_km_bd = fmt_vn(km_bd, 2)

        km_pxp = Decimal(str(random.choice([3143, 3147, 3210]))) / Decimal('1000')
        str_km_pxp = fmt_vn(km_pxp, 3)

        noidungcauhoi = (
            'Độ cao (so với mực nước biển) của bốn địa điểm địa lí được ghi nhận trong bảng sau:\\\\'
            '\\begin{center}'
            '\\begin{tabular}{|l|c|}'
            '\\hline '
            'Địa điểm & Độ cao so với mực nước biển \\\\ '
            '\\hline '
            'Thung lũng Chết & $-%s\\text{ m}$ \\\\ '
            '\\hline '
            'Rãnh Mariana & $%s\\text{ km}$ \\\\ '
            '\\hline '
            'Điểm khảo sát đáy Biển Đông & $-\\dfrac{%s}{25}\\text{ km}$ \\\\ '
            '\\hline '
            'Đỉnh núi Phan-xi-păng & $%s\\text{ km}$ \\\\ '
            '\\hline '
            '\\end{tabular}'
            '\\end{center}'
            'Xét tính đúng sai của các khẳng định sau:'
            % (m_tl, str_km_rm, tu_bd, str_km_pxp)
        )

        nb_da_1_d = '\\True Độ cao của Thung lũng Chết tính theo đơn vị ki-lô-mét là $%s\\text{ km}$' % str_km_tl
        nb_da_1_s = 'Độ cao của Thung lũng Chết tính theo đơn vị ki-lô-mét là $%s\\text{ km}$' % fmt_vn(km_tl * Decimal('10'), 2)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Đổi $-%s\\text{ m} = -\\dfrac{%s}{1000}\\text{ km} = %s\\text{ km}$.' % (m_tl, m_tl, str_km_tl)

        th_da_1_d = '\\True Điểm khảo sát đáy Biển Đông có độ cao thấp hơn Thung lũng Chết'
        th_da_1_s = 'Điểm khảo sát đáy Biển Đông có độ cao cao hơn Thung lũng Chết'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Ta có $-\\dfrac{%s}{25} = %s\\text{ km}$. Vì $%s < %s$ nên điểm khảo sát đáy Biển Đông thấp hơn Thung lũng Chết.' % (tu_bd, str_km_bd, str_km_bd, str_km_tl)

        vd_da_1_d = '\\True Trong bốn địa điểm trên, có ba địa điểm nằm dưới mực nước biển'
        vd_da_1_s = 'Trong bốn địa điểm trên, chỉ có hai địa điểm nằm dưới mực nước biển'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Các số hữu tỉ âm biểu diễn độ cao dưới mực nước biển gồm: $%s$; $%s$ và $%s$. Vậy có $3$ địa điểm nằm dưới mực nước biển.' % (str_km_tl, str_km_rm, str_km_bd)

        vdc_da_1_d = '\\True Thứ tự các địa điểm từ thấp nhất đến cao nhất là: Rãnh Mariana, Đáy Biển Đông, Thung lũng Chết, Đỉnh Phan-xi-păng'
        vdc_da_1_s = 'Thứ tự các địa điểm từ thấp nhất đến cao nhất là: Thung lũng Chết, Đáy Biển Đông, Rãnh Mariana, Đỉnh Phan-xi-păng'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Vì $%s < %s < %s < %s$ nên thứ tự từ thấp nhất đến cao nhất là: Rãnh Mariana, Đáy Biển Đông, Thung lũng Chết, Đỉnh Phan-xi-păng.' % (str_km_rm, str_km_bd, str_km_tl, str_km_pxp)

        def count_true_answers(answers):
            return sum('\\True' in ans for ans in answers)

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
