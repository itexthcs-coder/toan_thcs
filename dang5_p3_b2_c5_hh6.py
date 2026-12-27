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

def bt_dang5_p3_b2_c5_hh6(self):
    # Dạng 5: Tính số đo góc khi biết hiệu hai góc kề bù tại tâm đối xứng O của hình bình hành (TikZ)
    ten = random.choice(['ABCD', 'MNPQ'])
    d0, d1, d2, d3 = ten[0], ten[1], ten[2], ten[3]
    diff = random.choice([20, 30, 40, 50, 60, 70, 80, 90, 100])
    bigger = (180 + diff) // 2
    smaller = (180 - diff) // 2
    ask_bigger = random.choice([True, False])
    ans = bigger if ask_bigger else smaller
    kq_str = str(ans)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (%s) at (0,0);\n'
        '\\coordinate (%s) at (3.8,0);\n'
        '\\coordinate (%s) at (5.0,2.2);\n'
        '\\coordinate (%s) at (1.2,2.2);\n'
        '\\coordinate (O) at (2.5,1.1);\n'
        '\\draw[line width=1pt] (%s)--(%s)--(%s)--(%s)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (%s)--(%s) (%s)--(%s);\n'
        '\\fill (O) circle (1.2pt) node[above=2pt] {$O$};\n'
        '\\fill (%s) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[below left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (d3, d2, d1, d0, d0, d1, d2, d3, d0, d2, d1, d3, d0, d0, d1, d1, d2, d2, d3, d3)
    )

    if ask_bigger:
        target_ang = '\\widehat{%sO%s}' % (d1, d2)
        noidungcauhoi = (
            'Cho hình bình hành $%s$ có tâm đối xứng $O$ là giao điểm của hai đường chéo $%s%s$ và $%s%s$ (như hình vẽ). Biết góc $\\widehat{%sO%s}$ lớn hơn góc $\\widehat{%sO%s}$ là $%s^\\circ$. Số đo góc $%s$ bằng bao nhiêu độ?\n%s'
            % (ten, d0, d2, d1, d3, d0, d3, d0, d1, diff, target_ang, tikz)
        )
        loigiai = (
            'Vì $O$ nằm trên đường thẳng $%s%s$ nên hai góc $\\widehat{%sO%s}$ và $\\widehat{%sO%s}$ là hai góc kề bù, có tổng số đo bằng $180^\\circ$.\\\\'
            'Số đo góc $\\widehat{%sO%s}$ là: $\\dfrac{180^\\circ + %s^\\circ}{2} = %s^\\circ$.\\\\'
            'Khi quay hình bình hành một nửa vòng quanh tâm đối xứng $O$, đỉnh $%s$ biến thành $%s$ và $%s$ biến thành $%s$, nên góc $\\widehat{%sO%s}$ chồng khít lên góc $\\widehat{%sO%s}$.\\\\'
            'Do đó $%s = %s^\\circ$.\\\\'
            'Vậy đáp án là $%s$.'
            % (d1, d3, d0, d3, d0, d1, d0, d3, diff, bigger, d0, d2, d3, d1, d0, d3, d2, d1, target_ang, kq_str, kq_str)
        )
    else:
        target_ang = '\\widehat{%sO%s}' % (d2, d3)
        noidungcauhoi = (
            'Cho hình bình hành $%s$ có tâm đối xứng $O$ là giao điểm của hai đường chéo $%s%s$ và $%s%s$ (như hình vẽ). Biết góc $\\widehat{%sO%s}$ lớn hơn góc $\\widehat{%sO%s}$ là $%s^\\circ$. Số đo góc $%s$ bằng bao nhiêu độ?\n%s'
            % (ten, d0, d2, d1, d3, d0, d3, d0, d1, diff, target_ang, tikz)
        )
        loigiai = (
            'Vì $O$ nằm trên đường thẳng $%s%s$ nên hai góc $\\widehat{%sO%s}$ và $\\widehat{%sO%s}$ kề bù, có tổng bằng $180^\\circ$.\\\\'
            'Số đo góc $\\widehat{%sO%s}$ là: $\\dfrac{180^\\circ - %s^\\circ}{2} = %s^\\circ$.\\\\'
            'Khi quay hình bình hành một nửa vòng quanh tâm $O$, $%s$ biến thành $%s$ và $%s$ biến thành $%s$, nên góc $\\widehat{%sO%s}$ chồng khít lên góc $\\widehat{%sO%s}$.\\\\'
            'Do đó $%s = %s^\\circ$.\\\\'
            'Vậy đáp án là $%s$.'
            % (d1, d3, d0, d3, d0, d1, d0, d1, diff, smaller, d0, d2, d1, d3, d0, d1, d2, d3, target_ang, kq_str, kq_str)
        )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
