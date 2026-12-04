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


def bt_dang8_p4_b1_c1_ds7(self):
    # Dạng 8: Nhận diện hai cách viết bằng nhau của một số hữu tỉ và so sánh qua bài toán lợi nhuận
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([12, 14, 16])
        t1 = Decimal(str(-k)) - Decimal('0.75')
        str_t1 = fmt_vn(t1, 2)
        tu2 = 4 * k + 3
        str_t2 = '-\\dfrac{%s}{4}' % tu2

        m = random.choice([8, 9, 10])
        t3 = Decimal(str(m)) + Decimal('0.6')
        str_t3_hs = '%s\\dfrac{3}{5}' % m
        str_t3_tp = fmt_vn(t3, 1)
        t4 = Decimal(str(m)) + Decimal('0.65')
        str_t4 = fmt_vn(t4, 2)

        noidungcauhoi = (
            'Báo cáo tài chính của một cửa hàng ghi nhận mức lợi nhuận (tính theo đơn vị triệu đồng, số âm biểu thị lỗ) qua $4$ tuần như bảng sau:\\\\'
            '\\begin{center}'
            '\\begin{tabular}{|c|c|c|c|c|}'
            '\\hline '
            'Thời gian & Tuần $1$ & Tuần $2$ & Tuần $3$ & Tuần $4$ \\\\ '
            '\\hline '
            'Lợi nhuận (triệu đồng) & $%s$ & $%s$ & $%s$ & $%s$ \\\\ '
            '\\hline '
            '\\end{tabular}'
            '\\end{center}'
            'Xét tính đúng sai của các khẳng định sau:'
            % (str_t1, str_t2, str_t3_hs, str_t4)
        )

        nb_da_1_d = '\\True Lợi nhuận của Tuần $3$ viết dưới dạng số thập phân là $%s$ triệu đồng' % str_t3_tp
        nb_da_1_s = 'Lợi nhuận của Tuần $3$ viết dưới dạng số thập phân là $%s,35$ triệu đồng' % m
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Ta có $%s = %s + \\dfrac{3}{5} = %s + 0,6 = %s$ (triệu đồng).' % (str_t3_hs, m, m, str_t3_tp)

        th_da_1_d = '\\True Tuần $1$ và Tuần $2$ có kết quả kinh doanh ngang nhau'
        th_da_1_s = 'Tuần $2$ thua lỗ nhiều hơn Tuần $1$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Ta có $%s = %s$. Vì hai số hữu tỉ bằng nhau nên kết quả kinh doanh của Tuần $1$ và Tuần $2$ ngang nhau.' % (str_t2, str_t1)

        vd_da_1_d = '\\True Tuần $4$ là tuần cửa hàng đạt lợi nhuận cao nhất'
        vd_da_1_s = 'Tuần $3$ là tuần cửa hàng đạt lợi nhuận cao nhất'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'So sánh hai tuần có lãi: $%s > %s$ nên Tuần $4$ đạt lợi nhuận cao nhất.' % (str_t4, str_t3_tp)

        vdc_da_1_d = '\\True Hai tuần đầu cửa hàng đều thua lỗ với mức lỗ bằng nhau là $%s$ triệu đồng mỗi tuần' % fmt_vn(abs(t1), 2)
        vdc_da_1_s = 'Tổng kết $4$ tuần, số tiền lãi của Tuần $3$ nhiều hơn mức lỗ của Tuần $1$'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Vì $%s = %s < 0$ nên cả hai tuần đầu cửa hàng đều lỗ $%s$ triệu đồng mỗi tuần.' % (str_t1, str_t2, fmt_vn(abs(t1), 2))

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
