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

def bt_dang5_p3_b4_c3_hh7(self):
    # Dạng 5: Tính chất hai tia phân giác của hai góc đối đỉnh
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        xoy = random.randint(40, 130)
        if xoy % 2 != 0:
            xoy += 1
        mon = 180
        kq_str = str(mon)

        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (X) at (-2.5,-1.2);\n"
            "\\coordinate (X1) at (2.5,1.2);\n"
            "\\coordinate (Y) at (-1.2,2.2);\n"
            "\\coordinate (Y1) at (1.2,-2.2);\n"
            "\\coordinate (M) at (-2.3,0.6);\n"
            "\\coordinate (N) at (2.3,-0.6);\n"
            "\\draw[line width=1pt] (X)--(X1);\n"
            "\\draw[line width=1pt] (Y)--(Y1);\n"
            "\\draw[line width=1pt] (M)--(N);\n"
            "\\fill (O) circle (1pt) node[above right] {$O$};\n"
            "\\node[below left] at (X) {$x$};\n"
            "\\node[above right] at (X1) {$x'$};\n"
            "\\node[above left] at (Y) {$y$};\n"
            "\\node[below right] at (Y1) {$y'$};\n"
            "\\node[left] at (M) {$m$};\n"
            "\\node[right] at (N) {$n$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            "Cho hai đường thẳng $xx'$ và $yy'$ cắt nhau tại $O$. "
            "Tia $Om$ là tia phân giác của góc $\\widehat{xOy}$, tia $On$ là tia phân giác của góc $\\widehat{x'Oy'}$. "
            "Biết $\\widehat{xOy} = %s^\\circ$, tính số đo góc $\\widehat{mOn}$ (theo đơn vị độ).\n%s"
            % (xoy, hinh_ve)
        )

        loigiai = (
            "Vì hai đường thẳng $xx'$ và $yy'$ cắt nhau tại $O$ nên $\\widehat{xOy}$ và $\\widehat{x'Oy'}$ là hai góc đối đỉnh.\\\\*"
            "Theo định lí hai góc đối đỉnh thì bằng nhau, ta có $\\widehat{x'Oy'} = \\widehat{xOy} = %s^\\circ$.\\\\*"
            "Vì $Om$ là tia phân giác của $\\widehat{xOy}$ nên $\\widehat{mOy} = \\dfrac{1}{2}\\widehat{xOy} = %s^\\circ$.\\\\*"
            "Vì $On$ là tia phân giác của $\\widehat{x'Oy'}$ nên $\\widehat{x'On} = \\dfrac{1}{2}\\widehat{x'Oy'} = %s^\\circ$.\\\\*"
            "Mặt khác, hai góc $\\widehat{yOx'}$ và $\\widehat{xOy}$ kề bù nên $\\widehat{yOx'} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\*"
            "Do đó $\\widehat{mOn} = \\widehat{mOy} + \\widehat{yOx'} + \\widehat{x'On} = %s^\\circ + %s^\\circ + %s^\\circ = 180^\\circ$.\\\\*"
            "Vậy số đo góc $\\widehat{mOn}$ bằng $%s^\\circ$."
            % (xoy, xoy // 2, xoy // 2, xoy, 180 - xoy, xoy // 2, 180 - xoy, xoy // 2, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
