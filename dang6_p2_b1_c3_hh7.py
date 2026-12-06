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

def bt_dang6_p2_b1_c3_hh7(self):
    # Dạng 6: Tính chất đường phân giác và tia đối của tia phân giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        xoy = random.choice([64, 72, 76, 80, 84, 88, 96, 104])
        nua = xoy // 2
        
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (X) at (2.4,0);\n"
            "\\coordinate (Xp) at (-2.4,0);\n"
            "\\coordinate (Y) at (0.8,2.2);\n"
            "\\coordinate (Yp) at (-0.8,-2.2);\n"
            "\\coordinate (Z) at (1.9,1.5);\n"
            "\\coordinate (Zp) at (-1.9,-1.5);\n"
            "\\draw[line width=1pt] (Xp)--(X) (Yp)--(Y) (Zp)--(Z);\n"
            "\\fill (O) circle (1pt) node[above left] {$O$};\n"
            "\\node[right] at (X) {$x$};\n"
            "\\node[left] at (Xp) {$x'$};\n"
            "\\node[above] at (Y) {$y$};\n"
            "\\node[below] at (Yp) {$y'$};\n"
            "\\node[above right] at (Z) {$z$};\n"
            "\\node[below left] at (Zp) {$z'$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        
        noidungcauhoi = (
            "Cho hai đường thẳng $xx'$ và $yy'$ cắt nhau tại $O$. Gọi $Oz$ là tia phân giác của góc $\\widehat{xOy}$, $Oz'$ là tia đối của tia $Oz$ (như hình vẽ).%s"
            % hinh_ve
        )
        
        da_a_d = "\\True Đường thẳng $zz'$ là đường phân giác của góc $\\widehat{xOy}$"
        da_a_s = "Đường thẳng $zz'$ là đường trung trực của góc $\\widehat{xOy}$"
        lg_a = (
            "Theo định nghĩa, đường thẳng chứa tia phân giác của một góc được gọi là đường phân giác của góc đó. Vì $Oz$ là tia phân giác của $\\widehat{xOy}$ nên đường thẳng $zz'$ là đường phân giác của góc $\\widehat{xOy}$."
        )
        
        da_b_d = "\\True Hai góc $\\widehat{xOz}$ và $\\widehat{x'Oz'}$ là hai góc đối đỉnh"
        da_b_s = "Hai góc $\\widehat{xOz}$ và $\\widehat{x'Oz'}$ là hai góc kề bù"
        lg_b = (
            "Vì $Ox'$ là tia đối của tia $Ox$ và $Oz'$ là tia đối của tia $Oz$ nên hai góc $\\widehat{xOz}$ và $\\widehat{x'Oz'}$ là hai góc đối đỉnh."
        )
        
        da_c_d = "\\True Tia $Oz'$ là tia phân giác của góc $\\widehat{x'Oy'}$"
        da_c_s = "Tia $Oz'$ không phải là tia phân giác của góc $\\widehat{x'Oy'}$"
        lg_c = (
            "Ta có $\\widehat{x'Oz'} = \\widehat{xOz}$ (đối đỉnh) và $\\widehat{y'Oz'} = \\widehat{yOz}$ (đối đỉnh). Mà $\\widehat{xOz} = \\widehat{yOz}$ (do $Oz$ là tia phân giác của $\\widehat{xOy}$) nên $\\widehat{x'Oz'} = \\widehat{y'Oz'}$. Mặt khác tia $Oz'$ nằm giữa hai tia $Ox', Oy'$ nên $Oz'$ là tia phân giác của $\\widehat{x'Oy'}$."
        )
        
        da_d_d = "\\True Nếu $\\widehat{xOy} = %s^\\circ$ thì $\\widehat{y'Oz'} = %s^\\circ$" % (xoy, nua)
        da_d_s = "Nếu $\\widehat{xOy} = %s^\\circ$ thì $\\widehat{y'Oz'} = %s^\\circ$" % (xoy, xoy)
        lg_d = (
            "Khi $\\widehat{xOy} = %s^\\circ$, ta có $\\widehat{yOz} = \\dfrac{1}{2}\\widehat{xOy} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$. Vì $\\widehat{y'Oz'}$ và $\\widehat{yOz}$ đối đỉnh nên $\\widehat{y'Oz'} = %s^\\circ$."
            % (xoy, xoy, nua, nua)
        )
        
        while True:
            chon_a = random.choice([da_a_d, da_a_s])
            chon_b = random.choice([da_b_d, da_b_s])
            chon_c = random.choice([da_c_d, da_c_s])
            chon_d = random.choice([da_d_d, da_d_s])
            if 1 <= sum("\\True" in x for x in [chon_a, chon_b, chon_c, chon_d]) <= 3:
                break

    content = (
        "\\begin{minipage}{\\textwidth}\n"
        "\\begin{ex}\n" +
        str(noidungcauhoi) + "\n"
        "\\choiceTFn\n"
        "{" + str(chon_a) + "}\n"
        "{" + str(chon_b) + "}\n"
        "{" + str(chon_c) + "}\n"
        "{" + str(chon_d) + "}\n"
        "\\loigiai{\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item " + str(lg_a) + "\n"
        "\\item " + str(lg_b) + "\n"
        "\\item " + str(lg_c) + "\n"
        "\\item " + str(lg_d) + "\n"
        "\\end{enumEX}}\n"
        "\\end{ex}\n\\end{minipage}\n\n"
    )
    return content
