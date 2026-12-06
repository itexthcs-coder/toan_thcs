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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang17_p2_b2_c3_hh7(self):
    # Dạng 17: Ứng dụng thực tế - Kiểm tra độ song song của các đợt gỗ giá sách (Thông hiểu)
    goc_B = random.choice([85, 86, 87, 88])
    goc_bu_B = 180 - goc_B

    tikz = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (T1_top) at (1,3.2);'
        '\\coordinate (T1_bot) at (1,-0.5);'
        '\\coordinate (T2_top) at (4.5,3.2);'
        '\\coordinate (T2_bot) at (4.5,-0.5);'
        '\\coordinate (A1) at (0.5,2.2);'
        '\\coordinate (A2) at (5,2.2);'
        '\\coordinate (B1) at (0.5,0.6);'
        '\\coordinate (B2) at (5,0.4);'
        '\\draw[line width=1pt] (T1_top)--(T1_bot) node[below] {Thanh đứng $1$};'
        '\\draw[line width=1pt] (T2_top)--(T2_bot) node[below] {Thanh đứng $2$};'
        '\\draw[line width=1pt] (A1)--(A2) node[right] {Đợt gỗ $A$};'
        '\\draw[line width=1pt] (B1)--(B2) node[right] {Đợt gỗ $B$};'
        '\\draw[line width=1pt] (1,2.0)--(1.2,2.0)--(1.2,2.2);'
        '\\fill (1,2.2) circle (1pt);'
        '\\fill (1,0.58) circle (1pt);'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Một người thợ mộc đóng một chiếc giá sách treo tường gồm các đợt gỗ nằm ngang gắn vào các thanh gỗ đứng cố định như hình vẽ. Để kiểm tra hai đợt gỗ $A$ và $B$ đã song song với nhau chưa, bác thợ dùng thước đo góc kiểm tra góc tạo bởi thanh đứng thứ nhất với đợt gỗ $A$ được $90^\\circ$, và góc tạo bởi thanh đứng đó với đợt gỗ $B$ được $%s^\\circ$. %s'''
        % (goc_B, tikz)
    )

    nb_da_1_d = '\\True Hai góc bác thợ vừa đo nằm ở vị trí đồng vị trên cùng một thanh đứng'
    nb_da_1_s = 'Hai góc bác thợ vừa đo nằm ở vị trí đối đỉnh trên cùng một thanh đứng'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        '''Thanh đứng thứ nhất đóng vai trò là cát tuyến cắt hai đợt gỗ $A$ và $B$, hai góc đo được nằm ở vị trí đồng vị.'''
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Hai đợt gỗ $A$ và $B$ chưa song song với nhau'
    th_da_1_s = 'Hai đợt gỗ $A$ và $B$ đã song song với nhau vì độ chênh lệch góc rất nhỏ'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        '''Vì cặp góc đồng vị không bằng nhau ($90^\\circ \\neq %s^\\circ$) nên hai đợt gỗ $A$ và $B$ không song song với nhau.'''
        % (goc_B)
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Để đợt gỗ $B$ song song với đợt gỗ $A$, bác thợ cần điều chỉnh đợt gỗ $B$ sao cho góc tạo với thanh đứng bằng $90^\\circ$'
    vd_da_1_s = 'Để đợt gỗ $B$ song song với đợt gỗ $A$, bác thợ cần điều chỉnh đợt gỗ $B$ sao cho góc tạo với thanh đứng bằng $%s^\\circ$' % (goc_bu_B)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        '''Đợt gỗ $A$ đã vuông góc với thanh đứng thứ nhất, do đó để đợt gỗ $B$ song song với đợt gỗ $A$ thì $B$ cũng phải vuông góc với thanh đứng thứ nhất (tạo góc $90^\\circ$).'''
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Nếu hai thanh đứng song song với nhau và đợt gỗ $A$ vuông góc với thanh đứng thứ nhất thì $A$ cũng vuông góc với thanh đứng thứ hai'
    vdc_da_1_s = 'Nếu hai thanh đứng song song với nhau và đợt gỗ $A$ vuông góc với thanh đứng thứ nhất thì $A$ song song với thanh đứng thứ hai'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        '''Vì hai thanh đứng song song với nhau và đợt gỗ $A$ vuông góc với thanh đứng thứ nhất nên $A$ tạo với thanh đứng thứ hai cặp góc đồng vị bằng $90^\\circ$, tức là $A$ vuông góc với thanh đứng thứ hai.'''
    )
    list_vdc_2 = [loigiai_vdc_1]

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

    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

    combined_nb = list(zip(list_nb_1, list_nb_2))
    combined_th = list(zip(list_th_1, list_th_2))
    combined_vd = list(zip(list_vd_1, list_vd_2))
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))

    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn\n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{\n'
               '\\begin{enumEX}[a)]{1}\n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
