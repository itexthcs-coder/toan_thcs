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

def bt_dang5_p2_b1_c3_hh7(self):
    # Dạng 5: Tính toán số đo góc thông qua tia phân giác liên tiếp
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        aob = random.choice([100, 108, 116, 120, 124, 132, 140, 148, 156, 160])
        aoc = aob // 2
        aod = aoc // 2
        dob = aob - aod
        
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (A) at (2.6,0);\n"
            "\\coordinate (D) at (2.1,1.5);\n"
            "\\coordinate (C) at (0.8,2.4);\n"
            "\\coordinate (B) at (-1.8,1.8);\n"
            "\\draw[line width=1pt] (O)--(A) (O)--(D) (O)--(C) (O)--(B);\n"
            "\\fill (O) circle (1pt) node[below] {$O$};\n"
            "\\node[right] at (A) {$A$};\n"
            "\\node[above right] at (D) {$D$};\n"
            "\\node[above] at (C) {$C$};\n"
            "\\node[above left] at (B) {$B$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        
        noidungcauhoi = (
            "Cho góc $\\widehat{AOB}$ có số đo bằng $%s^\\circ$. Vẽ tia $OC$ là tia phân giác của góc $\\widehat{AOB}$, vẽ tia $OD$ là tia phân giác của góc $\\widehat{AOC}$ (như hình vẽ).%s"
            % (aob, hinh_ve)
        )
        
        da_a_d = "\\True Số đo góc $\\widehat{AOC}$ bằng $%s^\\circ$" % aoc
        da_a_s = "Số đo góc $\\widehat{AOC}$ bằng $%s^\\circ$" % (aoc + 10)
        lg_a = (
            "Vì tia $OC$ là tia phân giác của góc $\\widehat{AOB}$ nên $\\widehat{AOC} = \\widehat{COB} = \\dfrac{1}{2}\\widehat{AOB} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$."
            % (aob, aoc)
        )
        
        da_b_d = "\\True Tia $OD$ nằm giữa hai tia $OA$ và $OB$"
        da_b_s = "Tia $OC$ nằm giữa hai tia $OA$ và $OD$"
        lg_b = (
            "Tia $OC$ nằm giữa hai tia $OA, OB$ và tia $OD$ nằm giữa hai tia $OA, OC$ nên tia $OD$ nằm giữa hai tia $OA$ và $OB$."
        )
        
        da_c_d = "\\True Số đo góc $\\widehat{AOD}$ bằng $%s^\\circ$" % aod
        da_c_s = "Số đo góc $\\widehat{AOD}$ bằng $%s^\\circ$" % aoc
        lg_c = (
            "Vì tia $OD$ là tia phân giác của góc $\\widehat{AOC}$ nên $\\widehat{AOD} = \\widehat{DOC} = \\dfrac{1}{2}\\widehat{AOC} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$."
            % (aoc, aod)
        )
        
        da_d_d = "\\True Số đo góc $\\widehat{DOB}$ bằng $%s^\\circ$" % dob
        da_d_s = "Số đo góc $\\widehat{DOB}$ bằng $%s^\\circ$" % (dob - 15)
        lg_d = (
            "Vì tia $OD$ nằm giữa hai tia $OA$ và $OB$ nên $\\widehat{AOD} + \\widehat{DOB} = \\widehat{AOB} \\Rightarrow \\widehat{DOB} = %s^\\circ - %s^\\circ = %s^\\circ$."
            % (aob, aod, dob)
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
