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

def bt_dang10_p2_b2_c3_hh7(self):
    # Dạng 10: Hai tia lần lượt song song với hai cạnh của góc xOy (Vận dụng)
    goc_O = random.choice([45, 50, 55, 60, 65, 70])
    goc_Bt = 180 - goc_O

    tikz = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (O) at (0,0);'
        '\\coordinate (X) at (5,0);'
        '\\coordinate (Y) at (2.5,3.5);'
        '\\coordinate (A) at (2,0);'
        '\\coordinate (Z) at (4,2.8);'
        '\\coordinate (B) at (1.2,1.68);'
        '\\coordinate (T) at (4.5,1.68);'
        '\\draw[line width=1pt] (O)--(X) node[right] {$x$};'
        '\\draw[line width=1pt] (O)--(Y) node[above] {$y$};'
        '\\draw[line width=1pt] (A)--(Z) node[above] {$z$};'
        '\\draw[line width=1pt] (B)--(T) node[right] {$t$};'
        '\\fill (O) circle (1pt) node[below left] {$O$};'
        '\\fill (A) circle (1pt) node[below] {$A$};'
        '\\fill (B) circle (1pt) node[left] {$B$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Cho góc nhọn $\\widehat{xOy} = %s^\\circ$ như hình vẽ. Trên tia $Ox$ lấy điểm $A$ ($A \\neq O$), vẽ tia $Az$ nằm trong góc $\\widehat{xOy}$ sao cho $\\widehat{xAz} = %s^\\circ$. Trên tia $Oy$ lấy điểm $B$ ($B \\neq O$), vẽ tia $Bt$ nằm trong góc $\\widehat{xOy}$ sao cho $\\widehat{yBt} = %s^\\circ$. %s'''
        % (goc_O, goc_O, goc_Bt, tikz)
    )

    nb_da_1_d = '\\True Hai góc $\\widehat{xAz}$ và $\\widehat{xOy}$ ở vị trí đồng vị'
    nb_da_1_s = 'Hai góc $\\widehat{xAz}$ và $\\widehat{xOy}$ ở vị trí so le trong'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        '''Xét hai đường thẳng chứa tia $Az$ và tia $Oy$ bị cắt bởi đường thẳng $Ox$, hai góc $\\widehat{xAz}$ và $\\widehat{xOy}$ nằm ở vị trí đồng vị.'''
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Tia $Az$ song song với tia $Oy$'
    th_da_1_s = 'Tia $Az$ vuông góc với tia $Oy$'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        '''Vì $\\widehat{xAz} = \\widehat{xOy} = %s^\\circ$ và hai góc này ở vị trí đồng vị nên tia $Az$ song song với tia $Oy$.'''
        % (goc_O)
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Hai góc $\\widehat{yBt}$ và $\\widehat{xOy}$ ở vị trí trong cùng phía'
    vd_da_1_s = 'Hai góc $\\widehat{yBt}$ và $\\widehat{xOy}$ ở vị trí đồng vị'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        '''Xét hai đường thẳng chứa tia $Bt$ và tia $Ox$ bị cắt bởi đường thẳng $Oy$, hai góc $\\widehat{yBt}$ và $\\widehat{xOy}$ nằm ở miền trong và cùng một phía của đường thẳng $Oy$ nên chúng ở vị trí trong cùng phía.'''
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Đường thẳng chứa tia $Bt$ song song với đường thẳng chứa tia $Ox$'
    vdc_da_1_s = 'Đường thẳng chứa tia $Bt$ cắt đường thẳng chứa tia $Ox$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        '''Ta có $\\widehat{yBt} + \\widehat{xOy} = %s^\\circ + %s^\\circ = 180^\\circ$, suy ra góc kề bù với $\\widehat{yBt}$ (là $\\widehat{OBt}$) bằng $180^\\circ - %s^\\circ = %s^\\circ$. Vì $\\widehat{OBt} = \\widehat{xOy} = %s^\\circ$ ở vị trí so le trong nên đường thẳng chứa tia $Bt$ song song với đường thẳng chứa tia $Ox$.'''
        % (goc_Bt, goc_O, goc_Bt, goc_O, goc_O)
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
