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

def bt_dang9_p2_b4_c4_hh7(self):
    # Dạng 9: Đường cao AH của tam giác ABC, lấy D trên tia đối tia HA sao cho HD = HA
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ah = random.choice([4, 5, 6, 7, 8])
        ab = random.choice([9, 10, 11, 13])
        ac = random.choice([12, 14, 15, 17])

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4.6,0);\n'
            '\\coordinate (H) at (1.5,0);\n'
            '\\coordinate (A) at (1.5,2.2);\n'
            '\\coordinate (D) at (1.5,-2.2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (D)--(B) (D)--(C) (A)--(D);\n'
            '\\draw[line width=1pt] (1.5,0.25)--(1.75,0.25)--(1.75,0);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (H) circle (1pt) node[above right] {$H$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho $\\triangle ABC$ nhọn có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$. Kẻ $AH \\perp BC$ ($H \\in BC$) với $AH = %s\\text{ cm}$. Trên tia đối của tia $HA$ lấy điểm $D$ sao cho $HD = HA$. %s Xét tính đúng sai của các khẳng định sau:'
            % (ab, ac, ah, hinh_ve)
        )

        nb_da_1_d = '\\True $\\triangle AHB = \\triangle DHB$ theo trường hợp hai cạnh góc vuông'
        nb_da_1_s = '$\\triangle AHB = \\triangle DHB$ theo trường hợp cạnh huyền – cạnh góc vuông'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Xét $\\triangle AHB$ vuông tại $H$ và $\\triangle DHB$ vuông tại $H$ có $BH$ là cạnh góc vuông chung và $HA = HD = %s\\text{ cm}$. Vậy $\\triangle AHB = \\triangle DHB$ (hai cạnh góc vuông).' % ah

        th_da_1_d = '\\True $\\triangle AHC = \\triangle DHC$ theo trường hợp hai cạnh góc vuông'
        th_da_1_s = '$\\triangle AHC = \\triangle DHC$ theo trường hợp cạnh góc vuông – góc nhọn kề'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Xét $\\triangle AHC$ vuông tại $H$ và $\\triangle DHC$ vuông tại $H$ có $CH$ là cạnh góc vuông chung và $HA = HD = %s\\text{ cm}$. Vậy $\\triangle AHC = \\triangle DHC$ (hai cạnh góc vuông).' % ah

        vd_da_1_d = '\\True $DB = %s\\text{ cm}$ và $DC = %s\\text{ cm}$' % (ab, ac)
        vd_da_1_s = '$DB = %s\\text{ cm}$ và $DC = %s\\text{ cm}$' % (ac, ab)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Vì $\\triangle AHB = \\triangle DHB$ nên $DB = AB = %s\\text{ cm}$; vì $\\triangle AHC = \\triangle DHC$ nên $DC = AC = %s\\text{ cm}$.' % (ab, ac)

        vdc_da_1_d = '\\True $\\triangle ABC = \\triangle DBC$'
        vdc_da_1_s = '$\\triangle ABC$ và $\\triangle DBC$ có diện tích khác nhau'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Xét $\\triangle ABC$ và $\\triangle DBC$ có $AB = DB$, $AC = DC$ và $BC$ là cạnh chung. Vậy $\\triangle ABC = \\triangle DBC$ (c.c.c).'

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
