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

def bt_dang8_p2_b4_c3_hh7(self):
    # Dạng 8: Hai tia phân giác của cặp góc đồng vị tạo bởi cát tuyến với hai đường thẳng song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        half_g = random.randint(25, 40)
        g = 2 * half_g
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A1) at (-2.0,1.8);\n'
            '\\coordinate (A2) at (3.2,1.8);\n'
            '\\coordinate (B1) at (-2.0,0);\n'
            '\\coordinate (B2) at (3.2,0);\n'
            '\\coordinate (C1) at (-1.2,-0.8);\n'
            '\\coordinate (C2) at (1.5,2.8);\n'
            '\\coordinate (A) at (intersection of A1--A2 and C1--C2);\n'
            '\\coordinate (B) at (intersection of B1--B2 and C1--C2);\n'
            '\\coordinate (M) at (2.8,2.6);\n'
            '\\coordinate (N) at (2.1,0.8);\n'
            '\\draw[line width=1pt] (A1)--(A2) (B1)--(B2) (C1)--(C2) (A)--(M) (B)--(N);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (M) circle (1pt) node[right] {$m$};\n'
            '\\fill (N) circle (1pt) node[right] {$n$};\n'
            '\\node[below] at (A2) {$x$};\n'
            '\\node[below] at (B2) {$y$};\n'
            '\\node[left] at (A1) {$a$};\n'
            '\\node[left] at (B1) {$b$};\n'
            '\\node[above] at (C2) {$c$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Cho hai đường thẳng song song $a$ và $b$. Đường thẳng $c$ cắt $a$ tại $A$ và cắt $b$ tại $B$. '
            'Vẽ hai tia $Am$ và $Bn$ lần lượt là tia phân giác của một cặp góc đồng vị $\\widehat{xAc}$ và $\\widehat{yBc}$ (biết $\\widehat{xAc} = %s^\\circ$, như hình vẽ).\\\\\n'
            '%s' % (g, hinh_ve)
        )

        # Ý a
        nb_da_1_d = '\\True $\\widehat{xAc} = \\widehat{yBc} = %s^\\circ$ vì là hai góc đồng vị của hai đường thẳng song song' % (g)
        nb_da_1_s = '$\\widehat{xAc} + \\widehat{yBc} = 180^\\circ$ vì là hai góc đồng vị'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            'Vì $a // b$ nên theo tính chất hai đường thẳng song song, cặp góc đồng vị $\\widehat{xAc}$ và $\\widehat{yBc}$ bằng nhau và cùng bằng $%s^\\circ$.' % (g)
        )
        list_nb_2 = [loigiai_nb_1]

        # Ý b
        th_da_1_d = '\\True $\\widehat{mAc} = \\widehat{nBc} = %s^\\circ$ vì cùng bằng một nửa của hai góc bằng nhau' % (half_g)
        th_da_1_s = '$\\widehat{mAc} = \\widehat{nBc} = %s^\\circ$' % (g)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            'Vì $Am$ là tia phân giác của $\\widehat{xAc}$ nên $\\widehat{mAc} = \\dfrac{1}{2}\\widehat{xAc} = %s^\\circ$. '
            'Vì $Bn$ là tia phân giác của $\\widehat{yBc}$ nên $\\widehat{nBc} = \\dfrac{1}{2}\\widehat{yBc} = %s^\\circ$. Vậy $\\widehat{mAc} = \\widehat{nBc} = %s^\\circ$.' % (half_g, half_g, half_g)
        )
        list_th_2 = [loigiai_th_1]

        # Ý c
        vd_da_1_d = '\\True Hai góc $\\widehat{mAc}$ và $\\widehat{nBc}$ ở vị trí đồng vị đối với hai đường thẳng $Am, Bn$ và cát tuyến $c$'
        vd_da_1_s = 'Hai góc $\\widehat{mAc}$ và $\\widehat{nBc}$ ở vị trí so le trong đối với hai đường thẳng $Am, Bn$ và cát tuyến $c$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            'Quan sát hình vẽ, hai tia $Am$ và $Bn$ nằm cùng một phía đối với cát tuyến $c$ nên cặp góc $\\widehat{mAc}$ và $\\widehat{nBc}$ ở vị trí đồng vị.'
        )
        list_vd_2 = [loigiai_vd_1]

        # Ý d
        vdc_da_1_d = '\\True Hai tia phân giác $Am$ và $Bn$ nằm trên hai đường thẳng song song'
        vdc_da_1_s = 'Hai tia phân giác $Am$ và $Bn$ cắt nhau tại một điểm trên đường thẳng $c$'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            'Vì hai góc đồng vị $\\widehat{mAc}$ và $\\widehat{nBc}$ bằng nhau (cùng bằng $%s^\\circ$) nên theo dấu hiệu nhận biết hai đường thẳng song song, hai tia phân giác $Am$ và $Bn$ nằm trên hai đường thẳng song song.' % (half_g)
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
        if 1 <= count_true_answers(answers) <= 3:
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

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers_nb[0]) + '}\n' +
               '{' + str(shuffled_answers_th[0]) + '}\n' +
               '{' + str(shuffled_answers_vd[0]) + '}\n' +
               '{' + str(shuffled_answers_vdc[0]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
