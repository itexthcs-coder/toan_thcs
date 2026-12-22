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


def bt_dang19_p2_b2_c6_ds8(self):
    # Dạng 19: Thực tế năng suất & sản xuất - Bài toán thời gian hoàn thành đơn hàng
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        combos = []
        for x_val in [60, 80, 100, 120, 150]:
            for tang_them in [20, 25, 30, 40]:
                for ngay_dau in [4, 5, 6, 8]:
                    for con_lai in [400, 500, 600, 700, 800, 900, 1000]:
                        tong_ao = ngay_dau * x_val + con_lai
                        if 800 <= tong_ao <= 2200:
                            r = Rational(con_lai, x_val + tang_them)
                            if r.q <= 12:
                                combos.append((tong_ao, ngay_dau, tang_them, x_val, con_lai, r))
        tong_ao, ngay_dau, tang_them, x_val, con_lai, ngay_sau = random.choice(combos)
        tong_ngay = ngay_dau + ngay_sau
        max_x = tong_ao // ngay_dau
        ngay_sau_s = ngay_sau + 1 if ngay_sau.q > 1 else ngay_sau - 1
        tong_ngay_s = tong_ngay - 1 if tong_ngay > 2 else tong_ngay + 1

        noidungcauhoi = ('Một phân xưởng may nhận đơn hàng sản xuất $%s$ chiếc áo. Trong $%s$ ngày đầu, mỗi ngày phân xưởng may được $x$ chiếc áo ($x \\in \\mathbb{N}^*, x < %s$). Những ngày sau đó, nhờ cải tiến kỹ thuật nên mỗi ngày phân xưởng may tăng thêm $%s$ chiếc áo so với ban đầu. Xét tính đúng sai của các khẳng định sau:' % (tong_ao, ngay_dau, max_x, tang_them))

        # Ý a
        nb_da_1_d = '\\True Số áo phân xưởng còn phải may sau $%s$ ngày đầu là $%s - %sx$ (chiếc)' % (ngay_dau, tong_ao, ngay_dau)
        nb_da_1_s = 'Số áo phân xưởng còn phải may sau $%s$ ngày đầu là $%s + %sx$ (chiếc)' % (ngay_dau, tong_ao, ngay_dau)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('Trong $%s$ ngày đầu phân xưởng may được $%sx$ chiếc áo nên số áo còn lại là $%s - %sx$ (chiếc).' % (ngay_dau, ngay_dau, tong_ao, ngay_dau))

        # Ý b
        th_da_1_d = '\\True Phân thức biểu thị số ngày phân xưởng hoàn thành số áo còn lại là $\\dfrac{%s - %sx}{x + %s}$ (ngày)' % (tong_ao, ngay_dau, tang_them)
        th_da_1_s = 'Phân thức biểu thị số ngày phân xưởng hoàn thành số áo còn lại là $\\dfrac{%s}{x + %s}$ (ngày)' % (tong_ao, tang_them)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('Năng suất những ngày sau là $(x + %s)$ chiếc/ngày nên số ngày hoàn thành số áo còn lại là $\\dfrac{%s - %sx}{x + %s}$ (ngày).' % (tang_them, tong_ao, ngay_dau, tang_them))

        # Ý c
        vd_da_1_d = '\\True Với $x = %s$, phân thức ở ý b) có giá trị bằng $%s$ ngày' % (x_val, latex(ngay_sau))
        vd_da_1_s = 'Với $x = %s$, phân thức ở ý b) có giá trị bằng $%s$ ngày' % (x_val, latex(ngay_sau_s))
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('Thay $x = %s$ vào phân thức $\\dfrac{%s - %sx}{x + %s}$, ta được: $\\dfrac{%s - %s}{%s + %s} = \\dfrac{%s}{%s} = %s$ (ngày).' % (x_val, tong_ao, ngay_dau, tang_them, tong_ao, ngay_dau * x_val, x_val, tang_them, con_lai, x_val + tang_them, latex(ngay_sau)))

        # Ý d
        vdc_da_1_d = '\\True Nếu mỗi ngày ban đầu phân xưởng may được $%s$ chiếc áo thì tổng thời gian hoàn thành toàn bộ đơn hàng là $%s$ ngày' % (x_val, latex(tong_ngay))
        vdc_da_1_s = 'Nếu mỗi ngày ban đầu phân xưởng may được $%s$ chiếc áo thì tổng thời gian hoàn thành toàn bộ đơn hàng là $%s$ ngày' % (x_val, latex(tong_ngay_s))
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('Tổng thời gian hoàn thành đơn hàng là $%s + %s = %s$ (ngày).' % (ngay_dau, latex(ngay_sau), latex(tong_ngay)))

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

        combined = list(zip(answers, [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
        random.shuffle(combined)
        shuffled_answers, shuffled_solutions = zip(*combined)

    # Xuất câu hỏi trắc nghiệm đúng sai
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers[0]) + '}\n' +
               '{' + str(shuffled_answers[1]) + '}\n' +
               '{' + str(shuffled_answers[2]) + '}\n' +
               '{' + str(shuffled_answers[3]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions[0]) + '\n' +
               '\\item ' + str(shuffled_solutions[1]) + '\n' +
               '\\item ' + str(shuffled_solutions[2]) + '\n' +
               '\\item ' + str(shuffled_solutions[3]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
