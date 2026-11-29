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

def bt_dang16_p2_b3_c9_hh8(self):
    # Dạng 16 (Thực tế): Bài toán chiếc thang dựa vào tường
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([1, 2, 3])
        chan = 3 * k
        cao = 4 * k
        thang = 5 * k
        # Khi trượt chân thang ra vị trí cao mới = chan, thì độ cao mới = chan, tụt xuống = cao - chan
        tut_xuong = cao - chan
        tam_voi = fmt_vn(Decimal(str(cao)) + Decimal('1.8'))
        muc_tieu = fmt_vn(Decimal(str(cao)) + Decimal('1.5'))

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (C) at (0,0);\n'
            '\\coordinate (B) at (3,0);\n'
            '\\coordinate (A) at (0,4);\n'
            '\\draw[line width=1pt] (0,0)--(0,4.5);\n'
            '\\draw[line width=1pt] (0,0)--(4,0);\n'
            '\\draw[line width=1pt] (A)--(B);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\fill (C) circle (1pt) node[below left] {$C$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\node[above right] at (1.5,2) {$%s\\text{ m}$};\n'
            '\\node[below] at (1.5,0) {$%s\\text{ m}$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}' % (thang, chan)
        )

        noidungcauhoi = (
            '''Một chiếc thang cứu hỏa $AB$ dài $%s\\text{ m}$ được đặt dựa vào một bức tường thẳng đứng $AC$ (vuông góc với mặt đất $BC$). Chân thang $B$ đặt cách chân tường $C$ một khoảng $%s\\text{ m}$ như hình vẽ.%s'''
            % (thang, chan, hinh_ve)
        )

        # Ý a (nb)
        nb_da_1_d = '\\True Chiếc thang, mặt đất và bức tường tạo thành một tam giác vuông với cạnh huyền là chiều dài chiếc thang'
        nb_da_1_s = 'Chiếc thang, mặt đất và bức tường tạo thành một tam giác vuông với cạnh huyền là bức tường'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = '''Vì bức tường $AC$ vuông góc với mặt đất $BC$ tại $C$ nên tam giác $ABC$ vuông tại $C$, cạnh đối diện góc vuông là chiếc thang $AB$ đóng vai trò là cạnh huyền.'''

        # Ý b (th)
        th_da_1_d = '\\True Đầu trên của thang chạm tới bức tường ở độ cao $%s\\text{ m}$ so với mặt đất' % cao
        th_da_1_s = 'Đầu trên của thang chạm tới bức tường ở độ cao $%s\\text{ m}$ so với mặt đất' % (cao + 2)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = '''Áp dụng định lí Pythagore cho tam giác $ABC$ vuông tại $C$, ta có $AC = \\sqrt{AB^2 - BC^2} = \\sqrt{%s^2 - %s^2} = %s\\text{ (m)}$.''' % (thang, chan, cao)

        # Ý c (vd)
        vd_da_1_d = '\\True Nếu trượt chân thang ra xa chân tường đến vị trí cách tường $%s\\text{ m}$ thì đầu thang sẽ tụt xuống thêm $%s\\text{ m}$' % (cao, tut_xuong)
        vd_da_1_s = 'Nếu trượt chân thang ra xa chân tường đến vị trí cách tường $%s\\text{ m}$ thì đầu thang sẽ tụt xuống thêm $%s\\text{ m}$' % (cao, tut_xuong + 1)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            '''Khi chân thang cách tường $%s\\text{ m}$, độ cao mới của đầu thang là $\\sqrt{%s^2 - %s^2} = %s\\text{ (m)}$.\\\\
Vậy đầu thang đã tụt xuống thêm $%s - %s = %s\\text{ (m)}$.'''
            % (cao, thang, cao, chan, cao, chan, tut_xuong)
        )

        # Ý d (vdc)
        vdc_da_1_d = '\\True Khi chân thang cách tường $%s\\text{ m}$, người thợ đứng ở đỉnh thang với tầm tay với thêm $1,8\\text{ m}$ có thể chạm tới độ cao $%s\\text{ m}$' % (chan, muc_tieu)
        vdc_da_1_s = 'Khi chân thang cách tường $%s\\text{ m}$, người thợ đứng ở đỉnh thang với tầm tay với thêm $1,8\\text{ m}$ không thể chạm tới độ cao $%s\\text{ m}$' % (chan, muc_tieu)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = '''Tổng độ cao mà người thợ có thể với tới là $%s + 1,8 = %s\\text{ (m)}$. Vì $%s > %s$ nên người thợ hoàn toàn có thể chạm tới độ cao $%s\\text{ m}$.''' % (cao, tam_voi, tam_voi, muc_tieu, muc_tieu)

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
