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


def bt_dang15_p2_b2_c4_hh9(self):
    def fmt_dec(d):
        s = format(d.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    bo_dap = [
        (Decimal('3'), Decimal('3.5'), Decimal('1.25'), Decimal('1.5')),
        (Decimal('4'), Decimal('3.6'), Decimal('1.2'), Decimal('1.5')),
        (Decimal('3'), Decimal('4.0'), Decimal('1.25'), Decimal('1.6')),
        (Decimal('2.5'), Decimal('3.0'), Decimal('1.2'), Decimal('1.5')),
        (Decimal('4'), Decimal('4.5'), Decimal('1.25'), Decimal('1.5')),
        (Decimal('5'), Decimal('4.2'), Decimal('1.4'), Decimal('1.2')),
        (Decimal('3.5'), Decimal('4.8'), Decimal('1.6'), Decimal('1.2')),
        (Decimal('3'), Decimal('3.0'), Decimal('1.5'), Decimal('1.25')),
        (Decimal('4'), Decimal('3.0'), Decimal('1.25'), Decimal('1.8')),
        (Decimal('2'), Decimal('4.0'), Decimal('1.6'), Decimal('1.25'))
    ]
    ab_dec, h_dec, tan_d_dec, tan_c_dec = random.choice(bo_dap)
    dh_dec = h_dec / tan_d_dec
    ck_frac = Fraction(str(h_dec)) / Fraction(str(tan_c_dec))
    ck_val = float(ck_frac)
    ck_1dp_dec = Decimal(str(ck_val)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)

    cd_val = float(dh_dec) + float(ab_dec) + ck_val
    cd_2dp_str = str(Decimal(str(cd_val)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ',')
    cd_1dp_dec = Decimal(str(cd_val)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)

    ad_val = math.sqrt(float(h_dec)**2 + float(dh_dec)**2)
    bc_val = math.sqrt(float(h_dec)**2 + ck_val**2)
    ad_1dp_dec = Decimal(str(ad_val)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    bc_1dp_dec = Decimal(str(bc_val)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)

    ab_str = fmt_dec(ab_dec)
    h_str = fmt_dec(h_dec)
    tan_d_str = fmt_dec(tan_d_dec)
    tan_c_str = fmt_dec(tan_c_dec)
    dh_str = fmt_dec(dh_dec)
    dh_sai_str = fmt_dec(dh_dec + Decimal('1.6'))

    hc_bc_str = str(ck_1dp_dec).replace('.', ',')
    hc_bc_sai_str = str(ck_1dp_dec + Decimal('2.4')).replace('.', ',')
    if ck_frac.denominator == 1 or (ck_frac * 100).denominator == 1:
        ck_exact_str = fmt_dec(Decimal(ck_frac.numerator) / Decimal(ck_frac.denominator))
        ck_buoc = '%s \\approx %s' % (ck_exact_str, hc_bc_str) if ck_exact_str != hc_bc_str else ck_exact_str
    else:
        ck_exact_str = '\\dfrac{%s}{%s}' % (ck_frac.numerator, ck_frac.denominator)
        ck_buoc = '%s \\approx %s' % (ck_exact_str, hc_bc_str)

    cd_str = str(cd_1dp_dec).replace('.', ',')
    cd_sai_str = str(cd_1dp_dec - Decimal('1.4')).replace('.', ',')
    ad_str = str(ad_1dp_dec).replace('.', ',')
    bc_str = str(bc_1dp_dec).replace('.', ',')

    if ad_1dp_dec > bc_1dp_dec:
        ss_d = 'lớn hơn'
        ss_s = 'ngắn hơn'
        ket_ss = 'dài hơn'
    else:
        ss_d = 'nhỏ hơn'
        ss_s = 'dài hơn'
        ket_ss = 'ngắn hơn'

    noidungcauhoi = ('''Mặt cắt ngang của một đập ngăn nước có dạng hình thang $ABCD$ ($AB // CD$). Chiều rộng mặt trên $AB = %s\\text{ m}$, chiều cao của đập bằng $%s\\text{ m}$. Độ dốc của sườn $AD$ là $\\tan D = %s$ và độ dốc của sườn $BC$ là $\\tan C = %s$. Xét tính đúng sai của các khẳng định sau (độ dài làm tròn đến chữ số thập phân thứ nhất):'''
                     % (ab_str, h_str, tan_d_str, tan_c_str))

    # a)
    nb_da_1_d = '\\True Hình chiếu của sườn $AD$ trên đáy $CD$ có độ dài bằng $%s\\text{ m}$' % dh_str
    nb_da_1_s = 'Hình chiếu của sườn $AD$ trên đáy $CD$ có độ dài bằng $%s\\text{ m}$' % dh_sai_str
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('''Kẻ đường cao $AH \\perp CD$. Trong tam giác vuông $AHD$, ta có $DH = \\dfrac{AH}{\\tan D} = \\dfrac{%s}{%s} = %s\\text{ (m)}$.''' % (h_str, tan_d_str, dh_str))
    list_nb_2 = [loigiai_nb_1]

    # b)
    th_da_1_d = '\\True Hình chiếu của sườn $BC$ trên đáy $CD$ có độ dài xấp xỉ bằng $%s\\text{ m}$' % hc_bc_str
    th_da_1_s = 'Hình chiếu của sườn $BC$ trên đáy $CD$ có độ dài xấp xỉ bằng $%s\\text{ m}$' % hc_bc_sai_str
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('''Kẻ đường cao $BK \\perp CD$. Trong tam giác vuông $BKC$, ta có $CK = \\dfrac{BK}{\\tan C} = \\dfrac{%s}{%s} = %s\\text{ (m)}$.''' % (h_str, tan_c_str, ck_buoc))
    list_th_2 = [loigiai_th_1]

    # c)
    vd_da_1_d = '\\True Chiều rộng $CD$ của chân đập xấp xỉ bằng $%s\\text{ m}$' % cd_str
    vd_da_1_s = 'Chiều rộng $CD$ của chân đập xấp xỉ bằng $%s\\text{ m}$' % cd_sai_str
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('''Ta có $CD = DH + HK + CK = %s + %s + %s \\approx %s\\text{ (m)} \\approx %s\\text{ (m)}$.''' % (dh_str, ab_str, ck_exact_str, cd_2dp_str, cd_str))
    list_vd_2 = [loigiai_vd_1]

    # d)
    vdc_da_1_d = '\\True Chiều dài sườn $AD$ (xấp xỉ $%s\\text{ m}$) %s chiều dài sườn $BC$ (xấp xỉ $%s\\text{ m}$)' % (ad_str, ss_d, bc_str)
    vdc_da_1_s = 'Chiều dài sườn $AD$ %s chiều dài sườn $BC$' % ss_s
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('''Áp dụng định lí Pythagore: $AD = \\sqrt{%s^2 + %s^2} \\approx %s\\text{ (m)}$ và $BC = \\sqrt{%s^2 + \\left(%s\\right)^2} \\approx %s\\text{ (m)}$. Do đó sườn $AD$ %s sườn $BC$.''' % (h_str, dh_str, ad_str, h_str, ck_exact_str, bc_str, ket_ss))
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

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers_nb[0]) + '}\n' +
               '{' + str(shuffled_answers_th[0]) + '}\n' +
               '{' + str(shuffled_answers_vd[0]) + '}\n' +
               '{' + str(shuffled_answers_vdc[0]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
