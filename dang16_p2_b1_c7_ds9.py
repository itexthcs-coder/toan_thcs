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


def bt_dang16_p2_b1_c7_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        def fmt_vn(val):
            s = str(val)
            if '.' in s:
                s = s.rstrip('0').rstrip('.')
            return s.replace('.', ',')

        while True:
            avg_yr = random.choice([4, 5, 6, 7, 8])
            tong_dot = 25 * avg_yr
            f1 = random.choice([6, 8, 10, 12])
            ratio_dec = random.choice([Decimal('7.5'), Decimal('8'), Decimal('8.5'), Decimal('9'), Decimal('9.5'), Decimal('10')])
            f4_dec = Decimal(f1) * ratio_dec
            if f4_dec != int(f4_dec):
                continue
            f4 = int(f4_dec)
            f2 = random.randint(f1 + 2, f1 + 10)
            f3 = tong_dot - (f1 + f2 + f4)
            if f3 > f2 + 10 and f4 > f3 and (f3 + f4) * 100 > 82 * tong_dot:
                break

        pct_bl = (Decimal(f3 + f4) * Decimal(100) / Decimal(tong_dot)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        pct_bl_str = fmt_vn(pct_bl)
        ratio_str = fmt_vn(ratio_dec)

        tong_sai = tong_dot + random.choice([-10, 10, 15])
        ratio_sai_str = fmt_vn(ratio_dec - Decimal('0.5'))
        avg_sai = avg_yr + random.choice([-1, 1])

        noidungcauhoi = ('''Bảng thống kê dưới đây ghi lại số lượng một số loại thiên tai lớn xảy ra tại một khu vực trong giai đoạn $2000$–$2024$:
\\begin{center}
\\begin{tabular}{|c|c|c|c|c|}
\\hline
Loại thiên tai & Hạn hán & Sạt lở đất & Lũ lụt & Bão \\\\
\\hline
Số lượng & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}''' % (f1, f2, f3, f4))

        ######################################################################## Mệnh đề a ############################################################################
        nb_da_1_d = '\\True ' + ('Tổng số đợt thiên tai được thống kê trong giai đoạn này là $%s$ đợt' % tong_dot)
        nb_da_1_s = ('Tổng số đợt thiên tai được thống kê trong giai đoạn này là $%s$ đợt' % tong_sai)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

        ######################################################################## Mệnh đề b ############################################################################
        th_da_1_d = '\\True ' + ('Bão và lũ lụt là hai loại thiên tai xảy ra nhiều nhất, chiếm trên $80\\%$ tổng số đợt thiên tai')
        th_da_1_s = ('Bão và lũ lụt chiếm dưới $75\\%$ tổng số đợt thiên tai')
        list_th_da_1 = [th_da_1_d, th_da_1_s]

        ######################################################################## Mệnh đề c ############################################################################
        vd_da_1_d = '\\True ' + ('Tần số của bão gấp $%s$ lần tần số của hạn hán' % ratio_str)
        vd_da_1_s = ('Tần số của bão gấp $%s$ lần tần số của hạn hán' % ratio_sai_str)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

        ######################################################################## Mệnh đề d ############################################################################
        vdc_da_1_d = '\\True ' + ('Trung bình mỗi năm trong giai đoạn $25$ năm này (tính cả năm $2000$ và $2024$), khu vực chịu ảnh hưởng bởi $%s$ đợt thiên tai các loại trên' % avg_yr)
        vdc_da_1_s = ('Trung bình mỗi năm trong giai đoạn $25$ năm này, khu vực chịu ảnh hưởng bởi $%s$ đợt thiên tai các loại trên' % avg_sai)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

        def count_true_answers(answers):
            return sum('\\True' in ans for ans in answers)

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
            true_count = count_true_answers(answers)
            if 1 <= true_count <= 3:
                break

        loigiai_nb_1 = ('Đúng. Cỡ mẫu của bảng thống kê là $%s + %s + %s + %s = %s$ (đợt).' % (f1, f2, f3, f4, tong_dot)) if '\\True' in nb_da_1 else ('Sai. Cộng tần số của cả $4$ loại thiên tai ta được $%s + %s + %s + %s = %s$ (đợt).' % (f1, f2, f3, f4, tong_dot))
        loigiai_th_1 = ('Đúng. Tổng số đợt bão và lũ lụt là $%s + %s = %s$, chiếm $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%% > 80\\%%$.' % (f3, f4, f3 + f4, f3 + f4, tong_dot, pct_bl_str)) if '\\True' in th_da_1 else ('Sai. Bão và lũ lụt có $%s$ trên $%s$ đợt, chiếm khoảng $%s\\%%$ (lớn hơn $80\\%%$).' % (f3 + f4, tong_dot, pct_bl_str))
        loigiai_vd_1 = ('Đúng. Tỉ số tần số giữa bão và hạn hán là $\\dfrac{%s}{%s} = %s$.' % (f4, f1, ratio_str)) if '\\True' in vd_da_1 else ('Sai. Ta có $\\dfrac{%s}{%s} = %s$, vậy tần số của bão gấp $%s$ lần hạn hán.' % (f4, f1, ratio_str, ratio_str))
        loigiai_vdc_1 = ('Đúng. Giai đoạn $2000$–$2024$ gồm $25$ năm, trung bình mỗi năm có $\\dfrac{%s}{25} = %s$ (đợt).' % (tong_dot, avg_yr)) if '\\True' in vdc_da_1 else ('Sai. Chia tổng số $%s$ đợt cho $25$ năm ta được trung bình $\\dfrac{%s}{25} = %s$ đợt mỗi năm.' % (tong_dot, tong_dot, avg_yr))
        
        list_nb_1 = [nb_da_1]
        list_nb_2 = [loigiai_nb_1]
        combined_nb = list(zip(list_nb_1, list_nb_2))
        random.shuffle(combined_nb)
        shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
        
        list_th_1 = [th_da_1]
        list_th_2 = [loigiai_th_1]
        combined_th = list(zip(list_th_1, list_th_2))
        random.shuffle(combined_th)
        shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
        
        list_vd_1 = [vd_da_1]
        list_vd_2 = [loigiai_vd_1]
        combined_vd = list(zip(list_vd_1, list_vd_2))
        random.shuffle(combined_vd)
        shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
        
        list_vdc_1 = [vdc_da_1]
        list_vdc_2 = [loigiai_vdc_1]
        combined_vdc = list(zip(list_vdc_1, list_vdc_2))
        random.shuffle(combined_vdc)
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
