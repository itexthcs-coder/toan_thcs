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

def bt_dang7_p2_b1_c3_hh7(self):
    # Dạng 7: Tìm số đo hai góc kề bù khi biết hiệu số đo của chúng
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        hieu = random.choice([20, 28, 32, 40, 44, 52, 60, 68])
        m1 = (180 + hieu) // 2
        m2 = (180 - hieu) // 2
        nua_m1 = m1 // 2
        
        noidungcauhoi = (
            "Hai góc $\\widehat{M_1}$ và $\\widehat{M_2}$ là hai góc kề bù. Biết rằng $\\widehat{M_1} - \\widehat{M_2} = %s^\\circ$."
            % hieu
        )
        
        da_a_d = "\\True $\\widehat{M_1} + \\widehat{M_2} = 180^\\circ$"
        da_a_s = "$\\widehat{M_1} + \\widehat{M_2} = 90^\\circ$"
        lg_a = (
            "Vì $\\widehat{M_1}$ và $\\widehat{M_2}$ là hai góc kề bù nên tổng số đo của chúng bằng $180^\\circ$, tức là $\\widehat{M_1} + \\widehat{M_2} = 180^\\circ$."
        )
        
        da_b_d = "\\True Số đo góc $\\widehat{M_1}$ bằng $%s^\\circ$" % m1
        da_b_s = "Số đo góc $\\widehat{M_1}$ bằng $%s^\\circ$" % (m1 - 10)
        lg_b = (
            "Ta có $\\widehat{M_1} + \\widehat{M_2} = 180^\\circ$ và $\\widehat{M_1} - \\widehat{M_2} = %s^\\circ$.\\\\"
            "Suy ra $\\widehat{M_1} = \\dfrac{180^\\circ + %s^\\circ}{2} = %s^\\circ$."
            % (hieu, hieu, m1)
        )
        
        da_c_d = "\\True Số đo góc $\\widehat{M_2}$ bằng $%s^\\circ$" % m2
        da_c_s = "Số đo góc $\\widehat{M_2}$ bằng $%s^\\circ$" % (m2 + 10)
        lg_c = (
            "Số đo góc $\\widehat{M_2}$ là: $\\widehat{M_2} = 180^\\circ - %s^\\circ = %s^\\circ$."
            % (m1, m2)
        )
        
        da_d_d = "\\True Nếu vẽ tia $Mt$ là tia phân giác của $\\widehat{M_1}$ thì góc tạo bởi tia $Mt$ và cạnh chung của hai góc ban đầu bằng $%s^\\circ$" % nua_m1
        da_d_s = "Nếu vẽ tia $Mt$ là tia phân giác của $\\widehat{M_1}$ thì góc tạo bởi tia $Mt$ và cạnh chung của hai góc ban đầu bằng $%s^\\circ$" % (nua_m1 + 15)
        lg_d = (
            "Vì tia $Mt$ là tia phân giác của $\\widehat{M_1}$ nên tia $Mt$ chia $\\widehat{M_1}$ thành hai góc bằng nhau, mỗi góc bằng $\\dfrac{1}{2}\\widehat{M_1} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$. Do đó góc tạo bởi tia $Mt$ và cạnh chung của hai góc ban đầu bằng $%s^\\circ$."
            % (m1, nua_m1, nua_m1)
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
