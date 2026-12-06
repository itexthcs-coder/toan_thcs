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

def bt_dang4_p2_b2_c3_hh7(self):
    # Dạng 4: Hình thang và nhận biết cặp cạnh song song (Thông hiểu)
    goc_A = random.choice([105, 110, 115, 120, 125])
    goc_D = 180 - goc_A
    goc_C = random.choice([55, 60, 65, 70, 75])
    while goc_C == goc_D:
        goc_C = random.choice([55, 60, 65, 70, 75])
    goc_B = 180 - goc_C
    tong_AB = goc_A + goc_B

    tikz = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (D) at (0,0);'
        '\\coordinate (C) at (5,0);'
        '\\coordinate (A) at (1.2,2.2);'
        '\\coordinate (B) at (3.6,2.2);'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;'
        '\\fill (A) circle (1pt) node[above left] {$A$};'
        '\\fill (B) circle (1pt) node[above right] {$B$};'
        '\\fill (C) circle (1pt) node[below right] {$C$};'
        '\\fill (D) circle (1pt) node[below left] {$D$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Cho hình thang $ABCD$ có hai đáy $AB // CD$ như hình vẽ. Biết $\\widehat{A} = %s^\\circ$ và $\\widehat{C} = %s^\\circ$. %s'''
        % (goc_A, goc_C, tikz)
    )

    nb_da_1_d = '\\True Góc $\\widehat{A}$ và góc $\\widehat{D}$ là hai góc ở vị trí trong cùng phía đối với hai đường thẳng $AB, CD$ và cát tuyến $AD$'
    nb_da_1_s = 'Góc $\\widehat{A}$ và góc $\\widehat{D}$ là hai góc ở vị trí so le trong đối với hai đường thẳng $AB, CD$ và cát tuyến $AD$'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        '''Xét hai đường thẳng $AB$ và $CD$ bị cắt bởi đường thẳng $AD$, hai góc $\\widehat{A}$ và $\\widehat{D}$ nằm ở miền trong giữa hai đường thẳng và cùng nằm về một phía của cát tuyến $AD$ nên chúng là hai góc trong cùng phía.'''
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Số đo góc $\\widehat{D}$ bằng $%s^\\circ$' % (goc_D)
    th_da_1_s = 'Số đo góc $\\widehat{D}$ bằng $%s^\\circ$' % (goc_A)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        '''Vì $AB // CD$ nên hai góc trong cùng phía $\\widehat{A}$ và $\\widehat{D}$ bù nhau, tức là $\\widehat{A} + \\widehat{D} = 180^\\circ$. Suy ra $\\widehat{D} = 180^\\circ - %s^\\circ = %s^\\circ$.'''
        % (goc_A, goc_D)
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Góc $\\widehat{B}$ có số đo bằng $%s^\\circ$' % (goc_B)
    vd_da_1_s = 'Góc $\\widehat{B}$ có số đo bằng $%s^\\circ$' % (goc_B + 10)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        '''Vì $AB // CD$ nên hai góc trong cùng phía $\\widehat{B}$ và $\\widehat{C}$ bù nhau: $\\widehat{B} + \\widehat{C} = 180^\\circ$. Suy ra $\\widehat{B} = 180^\\circ - %s^\\circ = %s^\\circ$.'''
        % (goc_C, goc_B)
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Hai cạnh bên $AD$ và $BC$ cắt nhau nếu kéo dài'
    vdc_da_1_s = 'Hai cạnh bên $AD$ và $BC$ song song với nhau'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        '''Xét hai đường thẳng $AD$ và $BC$ bị cắt bởi đường thẳng $AB$, hai góc trong cùng phía là $\\widehat{A}$ và $\\widehat{B}$ có tổng $\\widehat{A} + \\widehat{B} = %s^\\circ + %s^\\circ = %s^\\circ \\neq 180^\\circ$. Do đó $AD$ và $BC$ không song song với nhau, nghĩa là chúng cắt nhau nếu kéo dài.'''
        % (goc_A, goc_B, tong_AB)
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
