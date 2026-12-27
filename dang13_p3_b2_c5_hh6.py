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

def bt_dang13_p3_b2_c5_hh6(self):
    # Dạng 13: Đoạn thẳng đối xứng qua tâm O, biết AN và AM (hoặc AB và MN), tính MN hoặc AB (TikZ)
    am_x2 = random.choice([3, 4, 5, 6, 7, 8])
    om_x2 = random.choice([3, 4, 5, 6, 7])
    an_x2 = am_x2 + 2 * om_x2
    ask_mn = random.choice([True, False])
    if ask_mn:
        while om_x2 >= 10:
            om_x2 = random.choice([3, 4, 5, 6, 7])
        an_x2 = am_x2 + 2 * om_x2
        if om_x2 % 2 != 0 and om_x2 >= 10:
            om_x2 = 7
        ans_dec = Decimal(om_x2)  # MN = 2 * OM = om_x2! Wait: if om_x2 = 5 -> MN = 5cm! Wait: 2*OM = om_x2 -> OM = om_x2/2!
        # Check: AN - AM = (am_x2 + 2*om_x2)/2 - am_x2/2 = om_x2!
        # So AN = Decimal(an_x2)/2, AM = Decimal(am_x2)/2, MN = om_x2 (luon nguyen tu 3..7, hoac thap phan neu am_x2 le va an_x2 chan!)
        # Hay cho om_x2 la x2 cua MN hoac cho an_x2 la 2*AN:
        if random.choice([True, False]):
            # De MN la so thap phan < 10 nhu 3,5; 4,5; 5,5; 6,5; 7,5
            mn_x2 = random.choice([7, 9, 11, 13, 15, 17, 19])
            am_x2 = random.choice([3, 4, 5, 6])
            an_x2 = am_x2 + mn_x2
            ans_dec = Decimal(mn_x2) / Decimal(2)
        else:
            mn_x2 = random.choice([8, 10, 12, 14, 16, 18, 20])
            am_x2 = random.choice([3, 4, 5, 6, 7])
            an_x2 = am_x2 + mn_x2
            ans_dec = Decimal(mn_x2) / Decimal(2)
    else:
        mn_x2 = random.choice([6, 8, 10, 12, 14])
        am_x2 = random.choice([4, 5, 6, 7, 8])
        an_x2 = am_x2 + mn_x2
        # AB = AN + NB = AN + AM = (an_x2 + am_x2)/2
        while (an_x2 + am_x2) % 2 != 0:
            am_x2 += 1
            an_x2 = am_x2 + mn_x2
        ans_dec = Decimal(an_x2 + am_x2) / Decimal(2)

    am_dec = Decimal(am_x2) / Decimal(2)
    an_dec = Decimal(an_x2) / Decimal(2)

    def fmt(d):
        s = format(d.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    am_str = fmt(am_dec)
    an_str = fmt(an_dec)
    kq_str = fmt(ans_dec)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(6,0);\n'
        '\\fill (0,0) circle (1.3pt) node[below] {$A$};\n'
        '\\fill (1.8,0) circle (1.3pt) node[below] {$M$};\n'
        '\\fill (3.0,0) circle (1.3pt) node[below] {$O$};\n'
        '\\fill (4.2,0) circle (1.3pt) node[below] {$N$};\n'
        '\\fill (6.0,0) circle (1.3pt) node[below] {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    if ask_mn:
        noidungcauhoi = (
            'Trên đoạn thẳng $AB$ nhận điểm $O$ làm tâm đối xứng (như hình vẽ), lấy điểm $M$ nằm giữa $A$ và $O$, rồi lấy điểm $N$ đối xứng với $M$ qua tâm $O$. Biết $AN = %s\\text{ cm}$ và $AM = %s\\text{ cm}$. Độ dài đoạn thẳng $MN$ bằng bao nhiêu xăng-ti-mét?\n%s'
            % (an_str, am_str, tikz)
        )
        loigiai = (
            'Vì $M$ nằm giữa $A$ và $O$ còn $N$ đối xứng với $M$ qua $O$ nên $M$ nằm giữa $A$ và $N$.\\\\'
            'Do đó độ dài đoạn thẳng $MN$ bằng:\\\\'
            '$MN = AN - AM = %s - %s = %s\\text{ (cm)}$.\\\\'
            'Vậy đáp án là $%s$.'
            % (an_str, am_str, kq_str, kq_str)
        )
    else:
        noidungcauhoi = (
            'Trên đoạn thẳng $AB$ nhận điểm $O$ làm tâm đối xứng (như hình vẽ), lấy điểm $M$ nằm giữa $A$ và $O$, rồi lấy điểm $N$ đối xứng với $M$ qua tâm $O$. Biết $AN = %s\\text{ cm}$ và $AM = %s\\text{ cm}$. Độ dài đoạn thẳng $AB$ bằng bao nhiêu xăng-ti-mét?\n%s'
            % (an_str, am_str, tikz)
        )
        loigiai = (
            'Vì $O$ là tâm đối xứng của đoạn thẳng $AB$ và $M, N$ đối xứng nhau qua $O$, nên khi quay một nửa vòng quanh $O$, đoạn $AM$ chồng khít lên đoạn $BN$, suy ra $BN = AM = %s\\text{ cm}$.\\\\'
            'Vì $N$ nằm giữa $A$ và $B$ nên:\\\\'
            '$AB = AN + NB = %s + %s = %s\\text{ (cm)}$.\\\\'
            'Vậy đáp án là $%s$.'
            % (am_str, an_str, am_str, kq_str, kq_str)
        )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
