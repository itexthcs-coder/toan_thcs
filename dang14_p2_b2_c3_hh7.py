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

def bt_dang14_p2_b2_c3_hh7(self):
    # Dạng 14: Nhận diện góc trong cùng phía có tổng khác 180 độ nên hai đường thẳng cắt nhau (Vận dụng)
    goc_O = random.choice([45, 50, 55, 60, 65])
    goc_zAx = 180 - goc_O
    tong_trong = 2 * goc_O

    tikz = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (O) at (0,0);'
        '\\coordinate (X) at (5,0);'
        '\\coordinate (Xp) at (-1.5,0);'
        '\\coordinate (Y) at (2.2,3);'
        '\\coordinate (Yp) at (-1.1,-1.5);'
        '\\coordinate (A) at (2.5,0);'
        '\\coordinate (Z) at (4.5,2.5);'
        '\\coordinate (Zp) at (0.9,-2);'
        '\\draw[line width=1pt] (Xp) node[left] {$x\x27$} -- (X) node[right] {$x$};'
        '\\draw[line width=1pt] (Yp) node[below] {$y\x27$} -- (Y) node[above] {$y$};'
        '\\draw[line width=1pt] (Zp) node[below] {$z\x27$} -- (Z) node[above] {$z$};'
        '\\fill (O) circle (1pt) node[below right] {$O$};'
        '\\fill (A) circle (1pt) node[below right] {$A$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Cho hai đường thẳng $xx\x27$ và $yy\x27$ cắt nhau tại $O$ sao cho $\\widehat{xOy} = %s^\\circ$. Trên tia $Ox$ lấy điểm $A$ ($A \\neq O$). Qua $A$ vẽ đường thẳng $zz\x27$ tạo với tia $Ax$ một góc $\\widehat{zAx} = %s^\\circ$ (tia $Az$ và tia $Oy$ nằm trên cùng một nửa mặt phẳng bờ $xx\x27$) như hình vẽ. %s'''
        % (goc_O, goc_zAx, tikz)
    )

    nb_da_1_d = '\\True Góc $\\widehat{zAO}$ có số đo bằng $%s^\\circ$' % (goc_O)
    nb_da_1_s = 'Góc $\\widehat{zAO}$ có số đo bằng $%s^\\circ$' % (goc_zAx)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        '''Vì $\\widehat{zAO}$ và $\\widehat{zAx}$ là hai góc kề bù nên $\\widehat{zAO} = 180^\\circ - %s^\\circ = %s^\\circ$.'''
        % (goc_zAx, goc_O)
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Hai góc $\\widehat{zAO}$ và $\\widehat{xOy}$ ở vị trí trong cùng phía'
    th_da_1_s = 'Hai góc $\\widehat{zAO}$ và $\\widehat{xOy}$ ở vị trí đồng vị'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        '''Xét hai đường thẳng $zz\x27$ và $yy\x27$ bị cắt bởi đường thẳng $xx\x27$, hai góc $\\widehat{zAO}$ và $\\widehat{xOy}$ nằm ở miền trong và cùng nằm trên một nửa mặt phẳng bờ $xx\x27$ nên chúng ở vị trí trong cùng phía.'''
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Đường thẳng $zz\x27$ cắt đường thẳng $yy\x27$'
    vd_da_1_s = 'Đường thẳng $zz\x27$ song song với đường thẳng $yy\x27$'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        '''Hai góc trong cùng phía là $\\widehat{zAO}$ và $\\widehat{xOy}$ có tổng $\\widehat{zAO} + \\widehat{xOy} = %s^\\circ + %s^\\circ = %s^\\circ \\neq 180^\\circ$. Do đó hai đường thẳng $zz\x27$ và $yy\x27$ không song song với nhau, nghĩa là chúng cắt nhau.'''
        % (goc_O, goc_O, tong_trong)
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Góc $\\widehat{z\x27AO}$ và góc $\\widehat{xOy}$ là hai góc so le trong nhưng không bằng nhau'
    vdc_da_1_s = 'Góc $\\widehat{z\x27AO}$ và góc $\\widehat{xOy}$ là hai góc so le trong và bằng nhau'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        '''Ta có $\\widehat{z\x27AO} = \\widehat{zAx} = %s^\\circ$ (hai góc đối đỉnh). Hai góc $\\widehat{z\x27AO}$ và $\\widehat{xOy}$ ở vị trí so le trong nhưng $\\widehat{z\x27AO} = %s^\\circ \\neq %s^\\circ = \\widehat{xOy}$.'''
        % (goc_zAx, goc_zAx, goc_O)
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
