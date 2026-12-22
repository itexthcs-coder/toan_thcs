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


def bt_dang14_p2_b2_c7_ds9(self):
    def fmt_vn(val):
        s = str(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    while True:
        revA, revB = random.choice([(300, 700), (400, 600), (350, 650), (400, 800), (500, 700), (300, 500)])
        pA = random.choice([55, 60, 65, 70])
        pB = random.choice([35, 40, 45])
        if (revA * pA) % 100 != 0 or (revB * pB) % 100 != 0:
            continue
        retA = (revA * pA) // 100
        retB = (revB * pB) // 100
        wsA = revA - retA
        wsB = revB - retB
        if retA >= retB or wsB <= wsA:
            continue
        tot_rev = revA + revB
        tot_ret = retA + retB
        if (tot_ret * 1000) % tot_rev == 0:
            break

    qA = 100 - pA
    qB = 100 - pB
    angA = round(pA * 3.6, 1)
    midA1 = round(angA / 2.0, 1)
    midA2 = round((angA + 360.0) / 2.0, 1)
    angB = round(pB * 3.6, 1)
    midB1 = round(angB / 2.0, 1)
    midB2 = round((angB + 360.0) / 2.0, 1)

    diff_ws = wsB - wsA
    diff_ws_sai = diff_ws + random.choice([-20, 20, 30])
    pct_ret_dec = Decimal(tot_ret * 100) / Decimal(tot_rev)
    pct_ret_str = fmt_vn(pct_ret_dec)
    pct_ret_sai_str = fmt_vn(pct_ret_dec + Decimal('1.5'))

    hinh_hai_quat = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) circle (1.5);\n'
        '\\draw[line width=1pt] (0,0) -- (0:1.5) (0,0) -- (%s:1.5);\n'
        '\\node at (%s:0.85) {$%s\\%%$};\n'
        '\\node at (%s:0.85) {$%s\\%%$};\n'
        '\\node[below] at (0,-1.7) {Chi nhánh A ($%s$ triệu)};\n'
        '\\draw[line width=1pt] (4.5,0) circle (1.5);\n'
        '\\draw[line width=1pt] (4.5,0) -- ++(0:1.5) (4.5,0) -- ++(%s:1.5);\n'
        '\\node at (4.5,0) [shift={(%s:0.85)}] {$%s\\%%$};\n'
        '\\node at (4.5,0) [shift={(%s:0.85)}] {$%s\\%%$};\n'
        '\\node[below] at (4.5,-1.7) {Chi nhánh B ($%s$ triệu)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (angA, midA1, pA, midA2, qA, revA, angB, midB1, pB, midB2, qB, revB)

    noidungcauhoi = ('Hai biểu đồ hình quạt tròn dưới đây biểu diễn cơ cấu doanh thu (gồm Bán lẻ và Bán sỉ) của Chi nhánh A (tổng doanh thu $%s$ triệu đồng) và Chi nhánh B (tổng doanh thu $%s$ triệu đồng) trong tháng $10$ (phần cung lớn hơn ở Chi nhánh A là Bán lẻ, ở Chi nhánh B là Bán sỉ):%sXét tính đúng sai của các khẳng định sau:' % (revA, revB, hinh_hai_quat))

    nb_da_1_d = '\\True Tỉ trọng doanh thu Bán lẻ của Chi nhánh A cao hơn của Chi nhánh B'
    nb_da_1_s = 'Tỉ trọng doanh thu Bán sỉ của Chi nhánh A cao hơn của Chi nhánh B'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Doanh thu Bán lẻ thực tế của Chi nhánh A nhỏ hơn doanh thu Bán lẻ thực tế của Chi nhánh B'
    th_da_1_s = 'Doanh thu Bán lẻ thực tế của Chi nhánh A lớn hơn doanh thu Bán lẻ thực tế của Chi nhánh B'
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Doanh thu Bán sỉ của Chi nhánh B nhiều hơn doanh thu Bán sỉ của Chi nhánh A là $%s$ triệu đồng' % diff_ws
    vd_da_1_s = 'Doanh thu Bán sỉ của Chi nhánh B nhiều hơn doanh thu Bán sỉ của Chi nhánh A là $%s$ triệu đồng' % diff_ws_sai
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Tính chung cả hai chi nhánh, tần số tương đối của doanh thu Bán lẻ là $%s\\%%$' % pct_ret_str
    vdc_da_1_s = 'Tính chung cả hai chi nhánh, tần số tương đối của doanh thu Bán lẻ là $%s\\%%$' % pct_ret_sai_str
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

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

    loigiai_nb_1 = ('Đúng. Tỉ trọng doanh thu Bán lẻ của Chi nhánh A là $%s\\%%$, cao hơn Chi nhánh B ($%s\\%%$).' % (pA, pB)) if '\\True' in nb_da_1 else ('Sai. Tỉ trọng doanh thu Bán sỉ của Chi nhánh A là $%s\\%%$, thấp hơn Chi nhánh B ($%s\\%%$).' % (qA, qB))
    loigiai_th_1 = ('Đúng. Doanh thu Bán lẻ của Chi nhánh A là $%s \\cdot %s\\%% = %s$ triệu đồng; của Chi nhánh B là $%s \\cdot %s\\%% = %s$ triệu đồng. Vì $%s < %s$ nên Chi nhánh A nhỏ hơn Chi nhánh B.' % (revA, pA, retA, revB, pB, retB, retA, retB)) if '\\True' in th_da_1 else ('Sai. Doanh thu Bán lẻ của Chi nhánh A là $%s$ triệu đồng, nhỏ hơn của Chi nhánh B là $%s$ triệu đồng.' % (retA, retB))
    loigiai_vd_1 = ('Đúng. Doanh thu Bán sỉ của Chi nhánh B là $%s \\cdot %s\\%% = %s$ triệu đồng; của Chi nhánh A là $%s \\cdot %s\\%% = %s$ triệu đồng. Chênh lệch là $%s - %s = %s$ triệu đồng.' % (revB, qB, wsB, revA, qA, wsA, wsB, wsA, diff_ws)) if '\\True' in vd_da_1 else ('Sai. Chênh lệch doanh thu Bán sỉ giữa Chi nhánh B và Chi nhánh A là $%s - %s = %s$ triệu đồng (không phải $%s$ triệu đồng).' % (wsB, wsA, diff_ws, diff_ws_sai))
    loigiai_vdc_1 = ('Đúng. Tổng doanh thu Bán lẻ cả hai chi nhánh là $%s + %s = %s$ triệu đồng trên tổng doanh thu $%s + %s = %s$ triệu đồng, chiếm tỉ lệ $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.' % (retA, retB, tot_ret, revA, revB, tot_rev, tot_ret, tot_rev, pct_ret_str)) if '\\True' in vdc_da_1 else ('Sai. Tần số tương đối của doanh thu Bán lẻ chung là $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$ (không phải $%s\\%%$).' % (tot_ret, tot_rev, pct_ret_str, pct_ret_sai_str))

    list_nb_2 = [loigiai_nb_1]
    list_th_2 = [loigiai_th_1]
    list_vd_2 = [loigiai_vd_1]
    list_vdc_2 = [loigiai_vdc_1]

    list_nb_1, list_th_1, list_vd_1, list_vdc_1 = [nb_da_1], [th_da_1], [vd_da_1], [vdc_da_1]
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
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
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
