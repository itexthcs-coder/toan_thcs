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


def bt_dang1_p4_b1_c1_ds7(self):
    # Dạng 1: Vận dụng so sánh các số hữu tỉ qua bài toán lãi suất tiết kiệm ngân hàng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        base = random.choice([4, 5, 6])
        ls1 = Decimal(str(base)) + Decimal('0.4')
        str_ls1 = fmt_vn(ls1, 2)
        ls2 = Decimal(str(base)) + Decimal('0.45')
        str_ls2 = '%s\\dfrac{9}{20}' % base
        tu3 = 20 * base + 11
        ls3 = Decimal(str(base)) + Decimal('0.55')
        str_ls3 = '\\dfrac{%s}{20}' % tu3
        ls4 = Decimal(str(base)) + Decimal('0.52')
        str_ls4 = fmt_vn(ls4, 2)

        str_ls2_tp = fmt_vn(ls2, 2)
        str_ls3_tp = fmt_vn(ls3, 2)

        noidungcauhoi = (
            'Một ngân hàng niêm yết lãi suất tiết kiệm kì hạn $12$ tháng cho bốn gói gửi khác nhau như bảng sau:\\\\'
            '\\begin{center}'
            '\\begin{tabular}{|c|c|c|c|c|}'
            '\\hline '
            'Gói tiết kiệm & Linh hoạt & Trực tuyến & Tích lũy & Ưu tiên \\\\ '
            '\\hline '
            'Lãi suất (\\%%/năm) & $%s$ & $%s$ & $%s$ & $%s$ \\\\ '
            '\\hline '
            '\\end{tabular}'
            '\\end{center}'
            'Xét tính đúng sai của các khẳng định sau:'
            % (str_ls1, str_ls2, str_ls3, str_ls4)
        )

        nb_da_1_d = '\\True Lãi suất của gói Trực tuyến viết dưới dạng số thập phân là $%s\\%%$/năm' % str_ls2_tp
        nb_da_1_s = 'Lãi suất của gói Trực tuyến viết dưới dạng số thập phân là $%s\\%%$/năm' % fmt_vn(ls2 + Decimal('0.04'), 2)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Ta có $%s = %s + \\dfrac{9}{20} = %s + 0,45 = %s$. Vậy lãi suất gói Trực tuyến là $%s\\%%$/năm.' % (str_ls2, base, base, str_ls2_tp, str_ls2_tp)

        th_da_1_d = '\\True Lãi suất của gói Tích lũy cao hơn lãi suất của gói Ưu tiên'
        th_da_1_s = 'Lãi suất của gói Tích lũy thấp hơn lãi suất của gói Ưu tiên'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Ta có $%s = %s$. Vì $%s > %s$ nên lãi suất của gói Tích lũy cao hơn lãi suất của gói Ưu tiên.' % (str_ls3, str_ls3_tp, str_ls3_tp, str_ls4)

        vd_da_1_d = '\\True Gói Linh hoạt có mức lãi suất thấp nhất trong bốn gói tiết kiệm'
        vd_da_1_s = 'Gói Trực tuyến có mức lãi suất thấp nhất trong bốn gói tiết kiệm'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Vì $%s < %s < %s < %s$ nên gói Linh hoạt có mức lãi suất thấp nhất trong bốn gói.' % (str_ls1, str_ls2_tp, str_ls4, str_ls3_tp)

        vdc_da_1_d = '\\True Sắp xếp các gói theo thứ tự lãi suất từ thấp đến cao là: Linh hoạt, Trực tuyến, Ưu tiên, Tích lũy'
        vdc_da_1_s = 'Sắp xếp các gói theo thứ tự lãi suất từ thấp đến cao là: Linh hoạt, Trực tuyến, Tích lũy, Ưu tiên'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Quy đổi về số thập phân: Linh hoạt ($%s\\%%$), Trực tuyến ($%s\\%%$), Ưu tiên ($%s\\%%$), Tích lũy ($%s\\%%$). Do $%s < %s < %s < %s$ nên thứ tự từ thấp đến cao là: Linh hoạt, Trực tuyến, Ưu tiên, Tích lũy.' % (str_ls1, str_ls2_tp, str_ls4, str_ls3_tp, str_ls1, str_ls2_tp, str_ls4, str_ls3_tp)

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
