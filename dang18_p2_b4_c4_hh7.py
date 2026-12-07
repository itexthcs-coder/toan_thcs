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

from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import time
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
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang18_p2_b4_c4_hh7(self):
    # Dạng 18 (Thực tế): Bài toán thả diều trên bãi đất phẳng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        day = random.choice([30, 35, 40, 45, 50])
        goc = random.choice([40, 45, 50, 55, 60])
        goc_giam = goc - 10

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (H) at (2.2,0);\n'
            '\\coordinate (C) at (2.2,2.4);\n'
            '\\coordinate (B) at (4.2,0);\n'
            '\\coordinate (K) at (6.4,0);\n'
            '\\coordinate (D) at (6.4,2.4);\n'
            '\\draw[line width=1pt] (A)--(H)--(C)--cycle (B)--(K)--(D)--cycle;\n'
            '\\draw[line width=1pt] (2.2,0.25)--(1.95,0.25)--(1.95,0) (6.4,0.25)--(6.15,0.25)--(6.15,0);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (H) circle (1pt) node[below right] {$H$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (K) circle (1pt) node[below right] {$K$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Hai bạn An (đứng tại $A$) và Bình (đứng tại $B$) cùng thả diều trên một bãi đất phẳng. Dây diều của An dài $AC = %s\\text{ m}$ và tạo với mặt đất một góc $\\widehat{CAH} = %s^\\circ$; dây diều của Bình cũng dài $BD = %s\\text{ m}$ và tạo với mặt đất một góc $\\widehat{DBK} = %s^\\circ$ (coi dây diều căng thẳng, tay cầm diều sát mặt đất, $H$ và $K$ lần lượt là hình chiếu vuông góc của hai con diều $C, D$ xuống mặt đất). %s Xét tính đúng sai của các khẳng định sau:'
            % (day, goc, day, goc, hinh_ve)
        )

        nb_da_1_d = '\\True $\\triangle AHC = \\triangle BKD$ theo trường hợp cạnh huyền – góc nhọn'
        nb_da_1_s = '$\\triangle AHC = \\triangle BKD$ theo trường hợp hai cạnh góc vuông'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Xét $\\triangle AHC$ vuông tại $H$ và $\\triangle BKD$ vuông tại $K$ có cạnh huyền $AC = BD = %s\\text{ m}$ và $\\widehat{CAH} = \\widehat{DBK} = %s^\\circ$. Vậy $\\triangle AHC = \\triangle BKD$ (cạnh huyền – góc nhọn).' % (day, goc)

        th_da_1_d = '\\True Độ cao của hai con diều so với mặt đất là bằng nhau ($CH = DK$)'
        th_da_1_s = 'Độ cao của con diều bạn An đang bay cao hơn con diều của bạn Bình'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Vì $\\triangle AHC = \\triangle BKD$ nên hai cạnh góc vuông tương ứng bằng nhau, suy ra $CH = DK$.'

        vd_da_1_d = '\\True Khoảng cách $AH$ bằng khoảng cách $BK$'
        vd_da_1_s = 'Khoảng cách $AH$ lớn hơn khoảng cách $BK$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Vì $\\triangle AHC = \\triangle BKD$ nên hai cạnh tương ứng bằng nhau, suy ra $AH = BK$.'

        vdc_da_1_d = '\\True Nếu gió thổi làm góc nghiêng dây diều của Bình giảm xuống còn $%s^\\circ$ (giữ nguyên độ dài dây) thì hai tam giác vuông không còn bằng nhau' % goc_giam
        vdc_da_1_s = 'Nếu gió thổi làm góc nghiêng dây diều của Bình giảm xuống còn $%s^\\circ$ (giữ nguyên độ dài dây) thì hai tam giác vuông vẫn bằng nhau' % goc_giam
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Khi góc nghiêng dây diều của Bình là $%s^\\circ$, hai góc nhọn của $\\triangle BKD$ là $%s^\\circ$ và $%s^\\circ$, khác với hai góc nhọn của $\\triangle AHC$ là $%s^\\circ$ và $%s^\\circ$, nên hai tam giác vuông không bằng nhau.' % (goc_giam, goc_giam, 90 - goc_giam, goc, 90 - goc)

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
            if 1 <= sum('\\True' in ans for ans in answers) <= 3:
                break

        combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
        combined_th = list(zip([th_da_1], [loigiai_th_1]))
        combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
        combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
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
