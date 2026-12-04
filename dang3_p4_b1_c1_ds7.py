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


def bt_dang3_p4_b1_c1_ds7(self):
    # Dạng 3: So sánh các số hữu tỉ âm qua nhiệt độ đông đặc của chất lỏng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        t_tn = Decimal(str(-random.choice([3883, 3891, 3912]))) / Decimal('100')
        str_tn = fmt_vn(t_tn, 2)

        int_re = random.choice([114, 115, 117])
        tu_re = random.choice([1, 3, 7, 9])
        t_re = Decimal(str(-int_re)) - Decimal(str(tu_re)) / Decimal('10')
        str_re_hs = '-%s\\dfrac{%s}{10}' % (int_re, tu_re)
        str_re_tp = fmt_vn(t_re, 1)

        tu_nb = random.choice([19, 21, 23])
        t_nb = Decimal(str(-tu_nb)) / Decimal('10')
        str_nb_ps = '-\\dfrac{%s}{10}' % tu_nb
        str_nb_tp = fmt_vn(t_nb, 1)

        t_xang = Decimal(str(-random.choice([605, 612, 598]))) / Decimal('10')
        str_xang = fmt_vn(t_xang, 1)

        noidungcauhoi = (
            'Nhiệt độ đông đặc của bốn chất lỏng ở áp suất tiêu chuẩn được cho trong bảng dưới đây:\\\\'
            '\\begin{center}'
            '\\begin{tabular}{|c|c|c|c|c|}'
            '\\hline '
            'Chất lỏng & Thủy ngân & Rượu etylic & Nước biển & Xăng \\\\ '
            '\\hline '
            'Nhiệt độ đông đặc ($^\\circ\\text{C}$) & $%s$ & $%s$ & $%s$ & $%s$ \\\\ '
            '\\hline '
            '\\end{tabular}'
            '\\end{center}'
            'Xét tính đúng sai của các khẳng định sau:'
            % (str_tn, str_re_hs, str_nb_ps, str_xang)
        )

        nb_da_1_d = '\\True Nhiệt độ đông đặc của nước biển viết dưới dạng số thập phân là $%s^\\circ\\text{C}$' % str_nb_tp
        nb_da_1_s = 'Nhiệt độ đông đặc của nước biển viết dưới dạng số thập phân là $%s^\\circ\\text{C}$' % fmt_vn(t_nb - Decimal('1'), 1)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Ta có $%s = %s$. Vậy nhiệt độ đông đặc của nước biển là $%s^\\circ\\text{C}$.' % (str_nb_ps, str_nb_tp, str_nb_tp)

        th_da_1_d = '\\True Nhiệt độ đông đặc của xăng thấp hơn nhiệt độ đông đặc của thủy ngân'
        th_da_1_s = 'Nhiệt độ đông đặc của xăng cao hơn nhiệt độ đông đặc của thủy ngân'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Vì $%s < %s$ nên nhiệt độ đông đặc của xăng thấp hơn thủy ngân.' % (str_xang, str_tn)

        vd_da_1_d = '\\True Rượu etylic là chất khó đông đặc nhất (có nhiệt độ đông đặc thấp nhất) trong bốn chất'
        vd_da_1_s = 'Thủy ngân là chất khó đông đặc nhất (có nhiệt độ đông đặc thấp nhất) trong bốn chất'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Ta có $%s = %s$. So sánh bốn số âm: $%s < %s < %s < %s$ nên rượu etylic có nhiệt độ đông đặc thấp nhất.' % (str_re_hs, str_re_tp, str_re_tp, str_xang, str_tn, str_nb_tp)

        vdc_da_1_d = '\\True Nếu hạ nhiệt độ môi trường xuống $-50^\\circ\\text{C}$ thì chỉ có thủy ngân và nước biển bị đông đặc'
        vdc_da_1_s = 'Nếu hạ nhiệt độ môi trường xuống $-50^\\circ\\text{C}$ thì cả bốn chất lỏng đều bị đông đặc'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Tại $-50^\\circ\\text{C}$, các chất có nhiệt độ đông đặc lớn hơn $-50^\\circ\\text{C}$ sẽ đông đặc. Vì $%s < %s < -50 < %s < %s$ nên chỉ có thủy ngân và nước biển đông đặc.' % (str_re_tp, str_xang, str_tn, str_nb_tp)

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
