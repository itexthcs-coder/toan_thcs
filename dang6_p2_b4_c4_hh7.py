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

def bt_dang6_p2_b4_c4_hh7(self):
    # Dạng 6: Phân biệt cạnh huyền và cạnh góc vuông qua độ dài cạnh cho trước
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_ba = random.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17)])
        a, b, c = bo_ba

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (M) at (0,0);\n'
            '\\coordinate (N) at (0,2.2);\n'
            '\\coordinate (P) at (3.2,0);\n'
            '\\coordinate (Q) at (4.8,0);\n'
            '\\coordinate (R) at (4.8,2.2);\n'
            '\\coordinate (S) at (8.0,0);\n'
            '\\draw[line width=1pt] (M)--(N)--(P)--cycle (Q)--(R)--(S)--cycle;\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0) (4.8,0.25)--(5.05,0.25)--(5.05,0);\n'
            '\\fill (M) circle (1pt) node[below left] {$M$};\n'
            '\\fill (N) circle (1pt) node[above left] {$N$};\n'
            '\\fill (P) circle (1pt) node[below right] {$P$};\n'
            '\\fill (Q) circle (1pt) node[below left] {$Q$};\n'
            '\\fill (R) circle (1pt) node[above left] {$R$};\n'
            '\\fill (S) circle (1pt) node[below right] {$S$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho hai tam giác vuông $\\triangle MNP$ (vuông tại $M$) và $\\triangle QRS$ (vuông tại $Q$). Biết $MN = %s\\text{ cm}$, $NP = %s\\text{ cm}$, $QR = %s\\text{ cm}$, $QS = %s\\text{ cm}$. %s Xét tính đúng sai của các khẳng định sau:'
            % (a, c, a, b, hinh_ve)
        )

        nb_da_1_d = '\\True Trong $\\triangle MNP$, $NP$ là cạnh huyền; trong $\\triangle QRS$, $RS$ là cạnh huyền'
        nb_da_1_s = 'Trong $\\triangle MNP$, $MN$ là cạnh huyền; trong $\\triangle QRS$, $QS$ là cạnh huyền'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Vì $\\triangle MNP$ vuông tại $M$ nên cạnh đối diện góc vuông là $NP$ (cạnh huyền); $\\triangle QRS$ vuông tại $Q$ nên cạnh đối diện góc vuông là $RS$ (cạnh huyền).'

        th_da_1_d = '\\True Chưa đủ điều kiện kết luận $\\triangle MNP = \\triangle QRS$ từ giả thiết trên'
        th_da_1_s = '$\\triangle MNP = \\triangle QRS$ theo trường hợp cạnh huyền – cạnh góc vuông'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Theo giả thiết, $NP = %s\\text{ cm}$ là cạnh huyền của $\\triangle MNP$, còn $QS = %s\\text{ cm}$ là cạnh góc vuông của $\\triangle QRS$ nên chưa có cặp cạnh huyền bằng nhau hoặc hai cặp cạnh góc vuông tương ứng bằng nhau.' % (c, b)

        vd_da_1_d = '\\True Nếu biết thêm $RS = %s\\text{ cm}$ thì $\\triangle MNP = \\triangle QRS$ theo trường hợp cạnh huyền – cạnh góc vuông' % c
        vd_da_1_s = 'Nếu biết thêm $RS = %s\\text{ cm}$ thì $\\triangle MNP = \\triangle QRS$ theo trường hợp hai cạnh góc vuông' % c
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Khi $RS = %s\\text{ cm}$ thì hai tam giác vuông $MNP$ và $QRS$ có cạnh huyền $NP = RS = %s\\text{ cm}$ và cạnh góc vuông $MN = QR = %s\\text{ cm}$, nên bằng nhau theo trường hợp cạnh huyền – cạnh góc vuông.' % (c, c, a)

        vdc_da_1_d = '\\True Nếu $MP = %s\\text{ cm}$ thì hai tam giác này bằng nhau theo trường hợp hai cạnh góc vuông' % b
        vdc_da_1_s = 'Nếu $MP = %s\\text{ cm}$ thì hai tam giác này bằng nhau theo trường hợp cạnh huyền – góc nhọn' % b
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Khi $MP = %s\\text{ cm}$ thì hai tam giác vuông $MNP$ và $QRS$ có $MN = QR = %s\\text{ cm}$ và $MP = QS = %s\\text{ cm}$, nên bằng nhau theo trường hợp hai cạnh góc vuông.' % (b, a, b)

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
