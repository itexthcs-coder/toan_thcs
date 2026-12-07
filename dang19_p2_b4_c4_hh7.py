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

def bt_dang19_p2_b4_c4_hh7(self):
    # Dạng 19 (Thực tế): Thiết kế hai cầu trượt thẳng trong công viên
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cao = random.choice(['1,8', '2,1', '2,4', '2,7', '3,0'])
        mang = random.choice(['3,5', '4,0', '4,5', '5,0'])

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (H) at (0,0);\n'
            '\\coordinate (A) at (3.2,0);\n'
            '\\coordinate (B) at (0,2.2);\n'
            '\\coordinate (K) at (4.6,0);\n'
            '\\coordinate (C) at (7.8,0);\n'
            '\\coordinate (D) at (4.6,2.2);\n'
            '\\draw[line width=1pt] (H)--(A)--(B)--cycle (K)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0) (4.6,0.25)--(4.85,0.25)--(4.85,0);\n'
            '\\fill (H) circle (1pt) node[below left] {$H$};\n'
            '\\fill (A) circle (1pt) node[below right] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (K) circle (1pt) node[below left] {$K$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Trong một công viên có hai cầu trượt thẳng dành cho trẻ em: cầu trượt thứ nhất mô hình bởi $\\triangle BHA$ vuông tại $H$ có độ cao cột trụ $BH = %s\\text{ m}$ và chiều dài máng trượt $BA = %s\\text{ m}$; cầu trượt thứ hai mô hình bởi $\\triangle DKC$ vuông tại $K$ có độ cao cột trụ $DK = %s\\text{ m}$ và chiều dài máng trượt $DC = %s\\text{ m}$. %s Xét tính đúng sai của các khẳng định sau:'
            % (cao, mang, cao, mang, hinh_ve)
        )

        nb_da_1_d = '\\True Mỗi cầu trượt là một tam giác vuông có cạnh huyền bằng $%s\\text{ m}$ và một cạnh góc vuông bằng $%s\\text{ m}$' % (mang, cao)
        nb_da_1_s = 'Mỗi cầu trượt là một tam giác vuông có hai cạnh góc vuông bằng $%s\\text{ m}$ và $%s\\text{ m}$' % (mang, cao)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Vì cột trụ đỡ vuông góc với mặt đất nên máng trượt là cạnh huyền dài $%s\\text{ m}$, cột trụ là cạnh góc vuông cao $%s\\text{ m}$.' % (mang, cao)

        th_da_1_d = '\\True $\\triangle BHA = \\triangle DKC$ theo trường hợp cạnh huyền – cạnh góc vuông'
        th_da_1_s = '$\\triangle BHA = \\triangle DKC$ theo trường hợp hai cạnh góc vuông'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Xét $\\triangle BHA$ vuông tại $H$ và $\\triangle DKC$ vuông tại $K$ có cạnh huyền $BA = DC = %s\\text{ m}$ và cạnh góc vuông $BH = DK = %s\\text{ m}$. Vậy $\\triangle BHA = \\triangle DKC$ (cạnh huyền – cạnh góc vuông).' % (mang, cao)

        vd_da_1_d = '\\True Khoảng cách từ chân cột trụ đến chân máng trượt của hai cầu trượt là bằng nhau ($HA = KC$)'
        vd_da_1_s = 'Khoảng cách từ chân cột trụ đến chân máng trượt của hai cầu trượt khác nhau'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Vì $\\triangle BHA = \\triangle DKC$ nên hai cạnh tương ứng bằng nhau, suy ra $HA = KC$.'

        vdc_da_1_d = '\\True Độ dốc (góc tạo bởi máng trượt và mặt đất) của hai cầu trượt là bằng nhau ($\\widehat{BAH} = \\widehat{DCK}$)'
        vdc_da_1_s = 'Độ dốc của cầu trượt thứ nhất lớn hơn cầu trượt thứ hai'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Vì $\\triangle BHA = \\triangle DKC$ nên hai góc tương ứng bằng nhau, suy ra $\\widehat{BAH} = \\widehat{DCK}$.'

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
