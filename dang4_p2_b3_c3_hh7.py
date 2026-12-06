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
from mpl_toolkits.mplot3d import Axes3D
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

def bt_dang4_p2_b3_c3_hh7(self):
    # Dạng 4: Bài toán tìm tham số x thông qua biểu thức đại số của các góc
    while True:
        a1 = random.choice([2, 3, 4])
        a2 = random.choice([4, 5, 6])
        if a1 < a2:
            x_val = random.randint(15, 25)
            b1 = random.choice([5, 10, 15, 20])
            angle = a1 * x_val + b1
            b2 = a2 * x_val - angle
            if 45 <= angle <= 85 and b2 > 0:
                break
    ke_bu = 180 - angle

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (M1) at (0,2.2);\n'
        '\\coordinate (M2) at (6,2.2);\n'
        '\\coordinate (N1) at (0,0);\n'
        '\\coordinate (N2) at (6,0);\n'
        '\\coordinate (P1) at (1.5,-0.6);\n'
        '\\coordinate (P2) at (4.5,2.8);\n'
        '\\coordinate (E) at (intersection of M1--M2 and P1--P2);\n'
        '\\coordinate (F) at (intersection of N1--N2 and P1--P2);\n'
        '\\draw[line width=1pt] (M1)--(M2) node[right] {$m$};\n'
        '\\draw[line width=1pt] (N1)--(N2) node[right] {$n$};\n'
        '\\draw[line width=1pt] (P1)--(P2) node[above right] {$p$};\n'
        '\\fill (E) circle (1pt) node[above left] {$E$};\n'
        '\\fill (F) circle (1pt) node[below right] {$F$};\n'
        '\\node at (3.2,1.9) {$(%sx+%s)^\\circ$};\n'
        '\\node at (2.8,0.3) {$(%sx-%s)^\\circ$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (a1, b1, a2, b2)

    noidungcauhoi = (
        'Cho hai đường thẳng song song $m$ và $n$. Một đường thẳng $p$ cắt $m$ tại $E$ và cắt $n$ tại $F$ sao cho hai góc so le trong có số đo lần lượt là $(%sx + %s)^\\circ$ và $(%sx - %s)^\\circ$ (như hình vẽ). Xét tính đúng sai của các khẳng định sau:\\*\n%s'
        % (a1, b1, a2, b2, tikz)
    )

    list_nb_da_1 = [
        '\\True Vì $m // n$ nên hai góc so le trong có số đo bằng nhau, tức là $%sx + %s = %sx - %s$' % (a1, b1, a2, b2),
        'Vì $m // n$ nên tổng số đo hai góc so le trong bằng $180^\\circ$, tức là $(%sx + %s) + (%sx - %s) = 180$' % (a1, b1, a2, b2)
    ]
    loigiai_nb_1 = (
        'Khi một đường thẳng cắt hai đường thẳng song song $m$ và $n$ thì hai góc so le trong bằng nhau nên ta có phương trình $%sx + %s = %sx - %s$.'
        % (a1, b1, a2, b2)
    )

    list_th_da_1 = [
        '\\True Giá trị của $x$ tìm được là $x = %s$' % x_val,
        'Giá trị của $x$ tìm được là $x = %s$' % (x_val + 5)
    ]
    loigiai_th_1 = (
        'Ta có $%sx + %s = %sx - %s \\Rightarrow (%s - %s)x = %s + %s \\Rightarrow %sx = %s \\Rightarrow x = %s$.'
        % (a1, b1, a2, b2, a2, a1, b1, b2, a2 - a1, b1 + b2, x_val)
    )

    list_vd_da_1 = [
        '\\True Số đo của mỗi góc so le trong nói trên là $%s^\\circ$' % angle,
        'Số đo của mỗi góc so le trong nói trên là $%s^\\circ$' % (angle + 10)
    ]
    loigiai_vd_1 = (
        'Thay $x = %s$ vào biểu thức $(%sx + %s)^\\circ$, ta được số đo mỗi góc so le trong là $(%s \\cdot %s + %s)^\\circ = %s^\\circ$.'
        % (x_val, a1, b1, a1, x_val, b1, angle)
    )

    list_vdc_da_1 = [
        '\\True Góc kề bù với một trong hai góc so le trong trên có số đo là $%s^\\circ$' % ke_bu,
        'Góc kề bù với một trong hai góc so le trong trên có số đo là $%s^\\circ$' % (ke_bu + 10)
    ]
    loigiai_vdc_1 = (
        'Góc kề bù với góc có số đo $%s^\\circ$ có số đo bằng $180^\\circ - %s^\\circ = %s^\\circ$.'
        % (angle, angle, ke_bu)
    )

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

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
