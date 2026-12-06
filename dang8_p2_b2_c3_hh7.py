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

def bt_dang8_p2_b2_c3_hh7(self):
    # Dạng 8: Biện luận tính song song qua cặp góc đồng vị chứa tham số x (Vận dụng)
    x_val = random.choice([20, 25, 30])
    goc = 2 * x_val + 30
    b2 = 4 * x_val - goc
    x_test = x_val + 5
    p_test = 2 * x_test + 30
    q_test = 4 * x_test - b2

    tikz = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (X1) at (0,2);'
        '\\coordinate (X2) at (5,2);'
        '\\coordinate (Y1) at (0,0);'
        '\\coordinate (Y2) at (5,0);'
        '\\coordinate (M1) at (1.5,3);'
        '\\coordinate (M2) at (3.5,-1);'
        '\\coordinate (P) at (intersection of X1--X2 and M1--M2);'
        '\\coordinate (Q) at (intersection of Y1--Y2 and M1--M2);'
        '\\draw[line width=1pt] (X1)--(X2) node[right] {$x$};'
        '\\draw[line width=1pt] (Y1)--(Y2) node[right] {$y$};'
        '\\draw[line width=1pt] (M1)--(M2) node[right] {$m$};'
        '\\fill (P) circle (1pt) node[above right] {$P$};'
        '\\fill (Q) circle (1pt) node[below left] {$Q$};'
        '\\node at ($(P)+(-0.35,-0.25)$) {$1$};'
        '\\node at ($(Q)+(-0.35,-0.25)$) {$1$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Cho đường thẳng $m$ cắt hai đường thẳng phân biệt $x$ và $y$ lần lượt tại $P$ và $Q$ tạo thành cặp góc đồng vị $\\widehat{P_1} = 2x + 30^\\circ$ và $\\widehat{Q_1} = 4x - %s^\\circ$ như hình vẽ. %s'''
        % (b2, tikz)
    )

    nb_da_1_d = '\\True Nếu $x = %s^\\circ$ thì $\\widehat{P_1} = \\widehat{Q_1} = %s^\\circ$' % (x_val, goc)
    nb_da_1_s = 'Nếu $x = %s^\\circ$ thì $\\widehat{P_1} = %s^\\circ$ và $\\widehat{Q_1} = %s^\\circ$' % (x_val, goc, goc + 10)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        '''Thay $x = %s^\\circ$, ta có $\\widehat{P_1} = 2 \\cdot %s^\\circ + 30^\\circ = %s^\\circ$ và $\\widehat{Q_1} = 4 \\cdot %s^\\circ - %s^\\circ = %s^\\circ$.'''
        % (x_val, x_val, goc, x_val, b2, goc)
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Với $x = %s^\\circ$, hai đường thẳng $x$ và $y$ song song với nhau' % (x_val)
    th_da_1_s = 'Với $x = %s^\\circ$, hai đường thẳng $x$ và $y$ cắt nhau' % (x_val)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        '''Khi $x = %s^\\circ$ thì cặp góc đồng vị $\\widehat{P_1}$ và $\\widehat{Q_1}$ bằng nhau (cùng bằng $%s^\\circ$), do đó đường thẳng $x$ song song với đường thẳng $y$.'''
        % (x_val, goc)
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Nếu $x = %s^\\circ$ thì hai đường thẳng $x$ và $y$ cắt nhau' % (x_test)
    vd_da_1_s = 'Nếu $x = %s^\\circ$ thì hai đường thẳng $x$ và $y$ song song với nhau' % (x_test)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        '''Khi $x = %s^\\circ$, ta có $\\widehat{P_1} = 2 \\cdot %s^\\circ + 30^\\circ = %s^\\circ$ và $\\widehat{Q_1} = 4 \\cdot %s^\\circ - %s^\\circ = %s^\\circ$. Vì $\\widehat{P_1} \\neq \\widehat{Q_1}$ nên hai đường thẳng $x$ và $y$ không song song, do đó chúng cắt nhau.'''
        % (x_test, x_test, p_test, x_test, b2, q_test)
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Chỉ có duy nhất một giá trị $x = %s^\\circ$ để đường thẳng $x$ song song với đường thẳng $y$' % (x_val)
    vdc_da_1_s = 'Tồn tại hai giá trị khác nhau của $x$ để đường thẳng $x$ song song với đường thẳng $y$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        '''Điều kiện để hai đường thẳng song song là $\\widehat{P_1} = \\widehat{Q_1} \\Leftrightarrow 2x + 30^\\circ = 4x - %s^\\circ \\Leftrightarrow 2x = %s^\\circ \\Leftrightarrow x = %s^\\circ$. Vậy chỉ có duy nhất một giá trị của $x$ thỏa mãn.'''
        % (b2, 30 + b2, x_val)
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
