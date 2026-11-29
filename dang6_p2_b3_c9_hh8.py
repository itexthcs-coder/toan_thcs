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


def fmt_vn(val):
    s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def round_vn(val, dec='0.1'):
    d = Decimal(str(val)).quantize(Decimal(dec), rounding=ROUND_HALF_UP)
    return fmt_vn(d)

def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang6_p2_b3_c9_hh8(self):
    # Dạng 6: Tính đường cao, diện tích tam giác cân và mở rộng tứ giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_ba = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17)]
        h, half_bc, ab = random.choice(bo_ba)
        bc = 2 * half_bc
        dien_tich = h * half_bc

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (5,0);\n'
            '\\coordinate (H) at (2.5,0);\n'
            '\\coordinate (A) at (2.5,2.5);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt, dashed] (A)--(H);\n'
            '\\draw[line width=1pt] (2.5,0.25)--(2.75,0.25)--(2.75,0);\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\node[above left] at (1.25,1.25) {$%s\\text{ cm}$};\n'
            '\\node[below] at (2.5,-0.3) {$BC = %s\\text{ cm}$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}' % (ab, bc)
        )

        noidungcauhoi = (
            '''Cho tam giác $ABC$ cân tại $A$ có cạnh đáy $BC = %s\\text{ cm}$ và cạnh bên $AB = %s\\text{ cm}$. Kẻ đường cao $AH$ ($H \\in BC$) như hình vẽ.%s'''
            % (bc, ab, hinh_ve)
        )

        # Ý a (nb)
        nb_da_1_d = '\\True Điểm $H$ là trung điểm của đoạn thẳng $BC$ nên $BH = %s\\text{ cm}$' % half_bc
        nb_da_1_s = 'Độ dài đoạn thẳng $BH$ bằng $%s\\text{ cm}$' % bc
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = '''Trong tam giác $ABC$ cân tại $A$, đường cao $AH$ đồng thời là đường trung tuyến nên $H$ là trung điểm của $BC$, suy ra $BH = \\frac{BC}{2} = \\frac{%s}{2} = %s\\text{ (cm)}$.''' % (bc, half_bc)

        # Ý b (th)
        th_da_1_d = '\\True Độ dài đường cao $AH$ bằng $%s\\text{ cm}$' % h
        th_da_1_s = 'Độ dài đường cao $AH$ bằng $%s\\text{ cm}$' % (h + 2)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            '''Xét tam giác $ABH$ vuông tại $H$, theo định lí Pythagore ta có: \\\\
$AH^2 = AB^2 - BH^2 = %s^2 - %s^2 = %s \\Rightarrow AH = %s\\text{ (cm)}$.'''
            % (ab, half_bc, h**2, h)
        )

        # Ý c (vd)
        vd_da_1_d = '\\True Diện tích của tam giác $ABC$ bằng $%s\\text{ cm}^2$' % dien_tich
        vd_da_1_s = 'Diện tích của tam giác $ABC$ bằng $%s\\text{ cm}^2$' % (2 * dien_tich)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = '''Diện tích tam giác $ABC$ là $S = \\frac{AH \\cdot BC}{2} = \\frac{%s \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.''' % (h, bc, dien_tich)

        # Ý d (vdc)
        vdc_da_1_d = '\\True Nếu kéo dài $AH$ một đoạn $HD = AH$ thì tứ giác $ABDC$ là hình thoi có độ dài hai đường chéo là $%s\\text{ cm}$ và $%s\\text{ cm}$' % (2 * h, bc)
        vdc_da_1_s = 'Nếu kéo dài $AH$ một đoạn $HD = AH$ thì tứ giác $ABDC$ là hình chữ nhật có độ dài hai đường chéo là $%s\\text{ cm}$ và $%s\\text{ cm}$' % (2 * h, bc)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            '''Vì $H$ là trung điểm của $BC$ và cũng là trung điểm của $AD$, đồng thời $AD \\perp BC$ nên tứ giác $ABDC$ là hình thoi.\\\\
Hai đường chéo của hình thoi có độ dài là $AD = 2AH = 2 \\cdot %s = %s\\text{ (cm)}$ và $BC = %s\\text{ cm}$.'''
            % (h, 2 * h, bc)
        )

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
            if 1 <= count_true_answers(answers) <= 3:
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
