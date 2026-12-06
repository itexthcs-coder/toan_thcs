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

def bt_dang9_p2_b2_c3_hh7(self):
    # Dạng 9: Đường gấp khúc ABCDE và kẻ tia phụ Cx song song với AB (Vận dụng)
    goc_B = random.choice([125, 130, 135, 140, 145])
    goc_BCx = 180 - goc_B
    goc_xCD = random.choice([30, 35, 40, 45, 50])
    goc_C = goc_BCx + goc_xCD
    goc_D = 180 - goc_xCD

    tikz = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (A) at (4,3);'
        '\\coordinate (B) at (1,3);'
        '\\coordinate (C) at (2.2,1.5);'
        '\\coordinate (D) at (1,0);'
        '\\coordinate (E) at (4,0);'
        '\\coordinate (X) at (4.5,1.5);'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E);'
        '\\draw[line width=1pt, dashed] (C)--(X) node[right] {$x$};'
        '\\fill (A) circle (1pt) node[right] {$A$};'
        '\\fill (B) circle (1pt) node[left] {$B$};'
        '\\fill (C) circle (1pt) node[left] {$C$};'
        '\\fill (D) circle (1pt) node[left] {$D$};'
        '\\fill (E) circle (1pt) node[right] {$E$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Cho đường gấp khúc $ABCDE$ như hình vẽ, biết $\\widehat{ABC} = %s^\\circ$, $\\widehat{BCD} = %s^\\circ$, $\\widehat{CDE} = %s^\\circ$. Kẻ tia $Cx$ nằm trong góc $\\widehat{BCD}$ sao cho $Cx // BA$. %s'''
        % (goc_B, goc_C, goc_D, tikz)
    )

    nb_da_1_d = '\\True Góc $\\widehat{ABC}$ và góc $\\widehat{BCx}$ là hai góc ở vị trí trong cùng phía'
    nb_da_1_s = 'Góc $\\widehat{ABC}$ và góc $\\widehat{BCx}$ là hai góc ở vị trí đồng vị'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        '''Xét hai đường thẳng $BA$ và $Cx$ bị cắt bởi đường thẳng $BC$, hai góc $\\widehat{ABC}$ và $\\widehat{BCx}$ nằm ở vị trí trong cùng phía.'''
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Số đo của góc $\\widehat{BCx}$ bằng $%s^\\circ$' % (goc_BCx)
    th_da_1_s = 'Số đo của góc $\\widehat{BCx}$ bằng $%s^\\circ$' % (goc_BCx + 10)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        '''Vì $Cx // BA$ nên hai góc trong cùng phía $\\widehat{ABC}$ và $\\widehat{BCx}$ bù nhau: $\\widehat{ABC} + \\widehat{BCx} = 180^\\circ$. Suy ra $\\widehat{BCx} = 180^\\circ - %s^\\circ = %s^\\circ$.'''
        % (goc_B, goc_BCx)
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Số đo của góc $\\widehat{xCD}$ bằng $%s^\\circ$' % (goc_xCD)
    vd_da_1_s = 'Số đo của góc $\\widehat{xCD}$ bằng $%s^\\circ$' % (goc_xCD + 10)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        '''Vì tia $Cx$ nằm trong góc $\\widehat{BCD}$ nên $\\widehat{BCx} + \\widehat{xCD} = \\widehat{BCD}$. Suy ra $\\widehat{xCD} = %s^\\circ - %s^\\circ = %s^\\circ$.'''
        % (goc_C, goc_BCx, goc_xCD)
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Đường thẳng chứa tia $AB$ song song với đường thẳng chứa tia $DE$'
    vdc_da_1_s = 'Đường thẳng chứa tia $AB$ cắt đường thẳng chứa tia $DE$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        '''Ta có $\\widehat{xCD} + \\widehat{CDE} = %s^\\circ + %s^\\circ = 180^\\circ$, mà hai góc này ở vị trí trong cùng phía nên $Cx // DE$. Mặt khác $Cx // BA$, hai đường thẳng phân biệt $AB$ và $DE$ cùng song song với $Cx$ (cùng vuông góc với đường thẳng vuông góc với $Cx$) nên $AB // DE$.'''
        % (goc_xCD, goc_D)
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
