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

def bt_dang20_p2_b4_c4_hh7(self):
    # Dạng 20 (Thực tế): Lắp đặt trụ đèn giao thông và hai dây cáp néo
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_dat = random.choice([50, 55, 60, 65, 70])
        goc_cot = 90 - goc_dat
        cap_dai = random.choice([5, 6, 7, 8, 9])

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4.4,0);\n'
            '\\coordinate (H) at (2.2,0);\n'
            '\\coordinate (A) at (2.2,2.8);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H);\n'
            '\\draw[line width=1pt] (2.2,0.25)--(2.45,0.25)--(2.45,0);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Một cột đèn giao thông $AH$ dựng thẳng đứng vuông góc với mặt đường phẳng tại $H$. Để giữ cột vững chắc, người ta kéo hai dây cáp thẳng $AB$ và $AC$ từ cùng một vị trí $A$ trên thân cột xuống hai điểm neo $B$ và $C$ trên mặt đường (nằm ở hai phía đối diện của chân cột $H$). Biết rằng góc tạo bởi hai dây cáp với cột đèn là bằng nhau ($\\widehat{BAH} = \\widehat{CAH}$), dây cáp $AB = %s\\text{ m}$ và dây cáp $AB$ tạo với mặt đường một góc $\\widehat{ABH} = %s^\\circ$. %s Xét tính đúng sai của các khẳng định sau:'
            % (cap_dai, goc_dat, hinh_ve)
        )

        nb_da_1_d = '\\True $\\triangle AHB = \\triangle AHC$ theo trường hợp cạnh góc vuông – góc nhọn kề'
        nb_da_1_s = '$\\triangle AHB = \\triangle AHC$ theo trường hợp cạnh huyền – cạnh góc vuông'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Xét $\\triangle AHB$ vuông tại $H$ và $\\triangle AHC$ vuông tại $H$ có cạnh góc vuông $AH$ chung và $\\widehat{BAH} = \\widehat{CAH}$ (giả thiết). Vậy $\\triangle AHB = \\triangle AHC$ (cạnh góc vuông – góc nhọn kề).'

        th_da_1_d = '\\True Dây cáp $AC$ có chiều dài bằng $%s\\text{ m}$' % cap_dai
        th_da_1_s = 'Dây cáp $AC$ có chiều dài bằng $%s\\text{ m}$' % (cap_dai + 2)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Vì $\\triangle AHB = \\triangle AHC$ nên hai cạnh huyền tương ứng bằng nhau, suy ra $AC = AB = %s\\text{ m}$.' % cap_dai

        vd_da_1_d = '\\True Hai điểm neo $B$ và $C$ cách đều chân cột đèn $H$ ($HB = HC$)'
        vd_da_1_s = 'Điểm neo $B$ gần chân cột $H$ hơn điểm neo $C$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Vì $\\triangle AHB = \\triangle AHC$ nên hai cạnh tương ứng bằng nhau, suy ra $HB = HC$.'

        vdc_da_1_d = '\\True Dây cáp $AC$ tạo với cột đèn một góc bằng $%s^\\circ$' % goc_cot
        vdc_da_1_s = 'Dây cáp $AC$ tạo với cột đèn một góc bằng $%s^\\circ$' % goc_dat
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Trong $\\triangle AHB$ vuông tại $H$ có $\\widehat{ABH} = %s^\\circ$, suy ra $\\widehat{BAH} = 90^\\circ - %s^\\circ = %s^\\circ$. Vì $\\widehat{CAH} = \\widehat{BAH}$ nên dây cáp $AC$ tạo với cột đèn một góc bằng $%s^\\circ$.' % (goc_dat, goc_dat, goc_cot, goc_cot)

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
