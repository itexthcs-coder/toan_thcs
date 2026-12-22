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


def bt_dang14_p2_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    def fmt_frac(num, den):
        fr = Fraction(num, den)
        if fr.denominator == 1:
            return str(fr.numerator)
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    if dang == '1':
        noidungcauhoi = ('Gieo đồng thời hai con xúc xắc cân đối và đồng chất I và II.')

        # Ý 1: Không có con nào xuất hiện mặt k chấm
        k_miss = random.randint(1, 6)
        nb_da_1_d = '\\True Xác suất của biến cố $G$: ``Không có con xúc xắc nào xuất hiện mặt $%s$ chấm\'\' là $\\dfrac{25}{36}$' % k_miss
        nb_da_1_s = 'Xác suất của biến cố $G$: ``Không có con xúc xắc nào xuất hiện mặt $%s$ chấm\'\' là $\\dfrac{5}{6}$' % k_miss
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('Mỗi con xúc xắc có $5$ khả năng xuất hiện mặt khác $%s$ chấm nên có $5 \\cdot 5 = 25$ kết quả thuận lợi.\\\\\nVậy $P(G) = \\dfrac{25}{36}$.' % k_miss)

        # Ý 2: Con I lẻ/chẵn và con II > t2 (hoặc < t2)
        par1 = random.choice(['lẻ', 'chẵn'])
        faces1 = [1, 3, 5] if par1 == 'lẻ' else [2, 4, 6]
        t2 = random.choice([3, 4, 5])
        faces2 = [x for x in range(1, 7) if x > t2]
        nH = len(faces1) * len(faces2)
        pH_true = fmt_frac(nH, 36)
        pH_false = fmt_frac(len(faces2), 6) if fmt_frac(len(faces2), 6) != pH_true else fmt_frac(nH + 3, 36)
        if pH_false == pH_true:
            pH_false = '\\dfrac{1}{4}'
        f1_str = '; '.join(str(x) for x in faces1)
        f2_str = '; '.join(str(x) for x in faces2)
        th_da_1_d = '\\True Xác suất của biến cố $H$: ``Số chấm xuất hiện trên con xúc xắc I là số %s và số chấm xuất hiện trên con xúc xắc II lớn hơn $%s$\'\' là $%s$' % (par1, t2, pH_true)
        th_da_1_s = 'Xác suất của biến cố $H$: ``Số chấm xuất hiện trên con xúc xắc I là số %s và số chấm xuất hiện trên con xúc xắc II lớn hơn $%s$\'\' là $%s$' % (par1, t2, pH_false)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('Con xúc xắc I có $%s$ mặt %s ($%s$), con xúc xắc II có $%s$ mặt lớn hơn $%s$ ($%s$).\\\\\nSuy ra có $%s \\cdot %s = %s$ kết quả thuận lợi. Vậy $P(H) = \\dfrac{%s}{36} = %s$.' % (len(faces1), par1, f1_str, len(faces2), t2, f2_str, len(faces1), len(faces2), nH, nH, pH_true))

        # Ý 3: Cả hai con đều lớn hơn t3
        t3 = random.choice([1, 2, 3, 4])
        faces3 = [x for x in range(1, 7) if x > t3]
        c3 = len(faces3)
        nK = c3 * c3
        pK_true = fmt_frac(nK, 36)
        pK_false = fmt_frac(c3, 6)
        f3_str = '; '.join(str(x) for x in faces3)
        vd_da_1_d = '\\True Xác suất của biến cố $K$: ``Số chấm xuất hiện trên cả hai con xúc xắc lớn hơn $%s$\'\' là $%s$' % (t3, pK_true)
        vd_da_1_s = 'Xác suất của biến cố $K$: ``Số chấm xuất hiện trên cả hai con xúc xắc lớn hơn $%s$\'\' là $%s$' % (t3, pK_false)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('Mỗi con xúc xắc có $%s$ mặt lớn hơn $%s$ ($%s$) nên có $%s \\cdot %s = %s$ kết quả thuận lợi.\\\\\nVậy $P(K) = \\dfrac{%s}{36} = %s$.' % (c3, t3, f3_str, c3, c3, nK, nK, pK_true))

        # Ý 4: Tỉ số hoặc quan hệ giữa hai con
        l_cases = [
            ('Số chấm xuất hiện trên con xúc xắc I gấp đôi số chấm trên con xúc xắc II',
             [(2, 1), (4, 2), (6, 3)], '\\dfrac{1}{12}', '\\dfrac{1}{6}'),
            ('Số chấm xuất hiện trên con xúc xắc I gấp ba lần số chấm trên con xúc xắc II',
             [(3, 1), (6, 2)], '\\dfrac{1}{18}', '\\dfrac{1}{12}'),
            ('Số chấm xuất hiện trên hai con xúc xắc bằng nhau',
             [(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6)], '\\dfrac{1}{6}', '\\dfrac{1}{12}'),
            ('Số chấm xuất hiện trên con xúc xắc I lớn hơn số chấm trên con xúc xắc II đúng $4$ đơn vị',
             [(5, 1), (6, 2)], '\\dfrac{1}{18}', '\\dfrac{1}{9}')
        ]
        l_desc, l_pairs, l_true_p, l_false_p = random.choice(l_cases)
        l_pairs_str = '; '.join('(%s, %s)' % p for p in l_pairs)
        vdc_da_1_d = '\\True Xác suất của biến cố $L$: ``%s\'\' là $%s$' % (l_desc, l_true_p)
        vdc_da_1_s = 'Xác suất của biến cố $L$: ``%s\'\' là $%s$' % (l_desc, l_false_p)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('Chỉ có $%s$ kết quả thuận lợi cho biến cố $L$ là $%s$.\\\\\nVậy $P(L) = \\dfrac{%s}{36} = %s$.' % (len(l_pairs), l_pairs_str, len(l_pairs), l_true_p))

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

        combined = list(zip([nb_da_1, th_da_1, vd_da_1, vdc_da_1],
                            [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
        random.shuffle(combined)
        shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
