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

def bt_dang17_p2_b4_c3_hh7(self):
    # Dạng 17 (Thực tế 2): Thiết kế đường ống dẫn nước gấp khúc giữa hai bức tường song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        gA = random.choice([28, 30, 32, 35, 40])
        gC = 90 - gA
        gABC_moi = random.choice([105, 110, 115, 120])
        gC_moi = gABC_moi - gA
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,2.4);\n'
            '\\coordinate (X) at (3.6,2.4);\n'
            '\\coordinate (C) at (0.2,0);\n'
            '\\coordinate (Y) at (3.6,0);\n'
            '\\coordinate (B) at (1.9,1.2);\n'
            '\\draw[line width=1pt] (X)--(A)--(B)--(C)--(Y);\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[left] {$C$};\n'
            '\\node[right] at (X) {$x$ (Tường $a$)};\n'
            '\\node[right] at (Y) {$y$ (Tường $b$)};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Một kĩ sư thiết kế đường ống dẫn nước đi vòng qua chướng ngại vật giữa hai bức tường song song $a$ và $b$. '
            'Đường ống bắt đầu từ điểm $A$ trên tường $a$ tạo với tường góc $\\widehat{xAB} = %s^\\circ$, đi tới điểm gấp khúc $B$, '
            'sau đó chuyển hướng đi tới điểm $C$ trên tường $b$ tạo với tường góc $\\widehat{yCB} = %s^\\circ$ (hai tia $Ax, Cy$ nằm trên hai bức tường song song và hướng về cùng một phía, như hình vẽ).\\\\\n'
            '%s' % (gA, gC, hinh_ve)
        )

        # Ý a
        nb_da_1_d = '\\True Để tính góc ngoặt $\\widehat{ABC}$, ta có thể kẻ đường thẳng phụ đi qua $B$ và song song với hai bức tường'
        nb_da_1_s = 'Để tính góc ngoặt $\\widehat{ABC}$, ta phải dùng thước đo độ đo trực tiếp trên bản vẽ'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            'Kẻ tia phụ $Bz$ đi qua $B$ và song song với hai bức tường $a, b$ giúp chia góc $\\widehat{ABC}$ thành hai góc so le trong với $\\widehat{xAB}$ và $\\widehat{yCB}$.'
        )
        list_nb_2 = [loigiai_nb_1]

        # Ý b
        th_da_1_d = '\\True Góc ngoặt $\\widehat{ABC}$ của đường ống bằng tổng của hai góc $%s^\\circ$ và $%s^\\circ$' % (gA, gC)
        th_da_1_s = 'Góc ngoặt $\\widehat{ABC}$ của đường ống bằng hiệu của hai góc $%s^\\circ$ và $%s^\\circ$' % (gC, gA)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            'Qua $B$ kẻ tia $Bz // Ax$ (và $Bz // Cy$), ta có $\\widehat{ABz} = \\widehat{xAB} = %s^\\circ$ và $\\widehat{CBz} = \\widehat{yCB} = %s^\\circ$ (các cặp góc so le trong). '
            'Do đó $\\widehat{ABC} = \\widehat{ABz} + \\widehat{CBz} = %s^\\circ + %s^\\circ$.' % (gA, gC, gA, gC)
        )
        list_th_2 = [loigiai_th_1]

        # Ý c
        vd_da_1_d = '\\True Tại điểm gấp khúc $B$, hai đoạn ống $AB$ và $BC$ vuông góc với nhau'
        vd_da_1_s = 'Tại điểm gấp khúc $B$, hai đoạn ống $AB$ và $BC$ tạo với nhau một góc tù'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            'Ta có $\\widehat{ABC} = %s^\\circ + %s^\\circ = 90^\\circ$, suy ra hai đoạn ống $AB$ và $BC$ vuông góc với nhau.' % (gA, gC)
        )
        list_vd_2 = [loigiai_vd_1]

        # Ý d
        vdc_da_1_d = '\\True Nếu giữ nguyên góc $%s^\\circ$ ở tường $a$ nhưng muốn góc ngoặt $\\widehat{ABC} = %s^\\circ$, kĩ sư phải điều chỉnh góc ở tường $b$ thành $%s^\\circ$' % (gA, gABC_moi, gC_moi)
        vdc_da_1_s = 'Nếu giữ nguyên góc $%s^\\circ$ ở tường $a$ nhưng muốn góc ngoặt $\\widehat{ABC} = %s^\\circ$, kĩ sư phải điều chỉnh góc ở tường $b$ thành $%s^\\circ$' % (gA, gABC_moi, gC_moi + 10)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            'Áp dụng công thức $\\widehat{ABC} = \\widehat{xAB} + \\widehat{yCB}$, ta suy ra $\\widehat{yCB} = %s^\\circ - %s^\\circ = %s^\\circ$.' % (gABC_moi, gA, gC_moi)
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
